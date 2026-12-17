import argparse, csv, hashlib, json, pathlib, sys, datetime, math

def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''): h.update(block)
    return h.hexdigest()

def load_simple_yaml(path):
    # Lecteur volontairement minimal : les valeurs complexes sont lues comme texte.
    out = {}
    for line in pathlib.Path(path).read_text(encoding='utf-8').splitlines():
        line=line.strip()
        if not line or line.startswith('#') or line.startswith('-'): continue
        if ':' in line:
            k,v=line.split(':',1); out[k.strip()] = v.strip().strip('"\'')
    return out

def audit_csv(path):
    result = {'file': str(path), 'rows': 0, 'france_rows': 0, 'waves': {}, 'columns': [],
              'missing_required': [], 'c1150_nonempty': 0, 'c1152_nonempty': 0,
              'c1152_sum_not_100': 0, 'c1152_invalid': 0}
    with open(path, newline='', encoding='utf-8-sig') as stream:
        reader = csv.DictReader(stream)
        result['columns'] = reader.fieldnames or []
        lower = {c.lower(): c for c in result['columns']}
        for required in ('a0010', 'a0020', 'a0030'):
            if required not in lower: result['missing_required'].append(required)
        p8 = [lower.get('c1150_'+str(i)) for i in range(1,9)]
        p10 = [lower.get('c1152_'+str(i)) for i in range(1,11)]
        for row in reader:
            result['rows'] += 1
            country = row.get(lower.get('a0020','a0020'), '')
            wave = row.get(lower.get('a0030','a0030'), '')
            if wave: result['waves'][wave] = result['waves'].get(wave, 0) + (1 if country == 'FR' else 0)
            if country != 'FR': continue
            result['france_rows'] += 1
            if any(c and row.get(c,'') not in ('', None) for c in p8): result['c1150_nonempty'] += 1
            if any(c and row.get(c,'') not in ('', None) for c in p10):
                result['c1152_nonempty'] += 1
                try:
                    vals = [float(row[c]) for c in p10]
                    if len(vals) != 10 or any((not math.isfinite(v)) or v < 0 or v > 100 for v in vals):
                        result['c1152_invalid'] += 1
                    elif abs(sum(vals) - 100) > 0.02:
                        result['c1152_sum_not_100'] += 1
                except (TypeError, ValueError):
                    result['c1152_invalid'] += 1
    return result

def run(config):
    root = pathlib.Path(__file__).resolve().parents[1]
    cfg = load_simple_yaml(root / 'config' / 'study.yml')
    var = load_simple_yaml(root / 'config' / 'variables.yml')
    raw = root / cfg.get('raw_dir','data/raw')
    out = root / cfg.get('output_dir','outputs') / datetime.datetime.now().strftime('%Y%m%dT%H%M%SZ')
    out.mkdir(parents=True, exist_ok=True)
    files = sorted(p for p in raw.rglob('*') if p.is_file()) if raw.exists() else []
    manifest = {'status':'blocked', 'stage':'source_inventory_and_csv_audit', 'model_estimation_performed':False, 'reason':None, 'run_root':str(out), 'files':[], 'config':cfg, 'variables':var, 'audits':[]}
    for p in files:
        manifest['files'].append({'path':str(p.relative_to(root)), 'sha256':sha256(p), 'bytes':p.stat().st_size})
        if p.suffix.lower() == '.csv': manifest['audits'].append(audit_csv(p))
    bins = (root/'config'/'probability_bins.yml').read_text(encoding='utf-8')
    csv_audits = [audit for audit in manifest['audits']]
    if not files:
        manifest['reason']='Aucun fichier CES dans data/raw/.'
    elif not csv_audits:
        manifest['reason']='Fichiers présents, mais aucun CSV exploitable pour l’audit.'
    else:
        missing = sorted({name for audit in csv_audits for name in audit.get('missing_required', [])})
        manifest['reason'] = (
            'Audit source/CSV exécuté, mais aucune estimation des caractéristiques, '
            'aucun modèle M0-M3 et aucune validation prédictive ne sont implémentés '
            'dans cette commande. Le statut reste donc bloqué : aucun résultat empirique '
            'ne peut être revendiqué.'
        )
        if missing:
            manifest['audit_warning'] = {
                'type': 'missing_required_columns',
                'columns': missing,
            }
        if cfg.get('analysis_mode') == 'post_wave31_c1152_only' and 'native_c1152_validated: true' in bins.lower():
            manifest['instrument_scope'] = 'native_c1152_only'
        elif 'validated: true' not in bins.lower():
            manifest['instrument_scope'] = 'cross_instrument_harmonisation_not_validated'
        else:
            manifest['instrument_scope'] = 'coding_validation_present_but_model_pipeline_missing'
    (out/'manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False),encoding='utf-8')
    (out/'run_status.txt').write_text(manifest['status']+'\n'+manifest['reason']+'\n',encoding='utf-8')
    print(json.dumps(manifest,ensure_ascii=False,indent=2))
    return 0 if manifest['status']=='ready_for_full_pipeline' else 2

if __name__ == '__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('--config', required=True); ap.add_argument('command', choices=['run','audit']); args=ap.parse_args(); sys.exit(run(args.config))
