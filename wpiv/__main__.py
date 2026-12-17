"""Command-line entry point for the WP IV data audit.

The YAML reader intentionally supports only flat scalar keys. Nested YAML is
preserved as text/ignored; this module consumes only documented top-level keys.
"""
import argparse
import csv
import datetime
import hashlib
import json
import math
import pathlib
import sys


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def load_simple_yaml(path):
    """Read flat scalar YAML keys; reject duplicate top-level keys."""
    path = pathlib.Path(path)
    out = {}
    for number, raw_line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if raw_line[:1].isspace():
            continue
        line = raw_line.strip()
        if not line or line.startswith("#") or line.startswith("-"):
            continue
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        if not key:
            continue
        if key in out:
            raise ValueError(f"duplicate configuration key {key!r} at line {number}")
        out[key] = value.strip().strip('"').strip("'")
    return out


def _resolve_from_root(root, value):
    path = pathlib.Path(value)
    return path if path.is_absolute() else root / path


def audit_csv(path):
    result = {
        "file": str(path), "rows": 0, "france_rows": 0, "waves": {},
        "columns": [], "missing_required": [], "c1150_nonempty": 0,
        "c1152_nonempty": 0, "c1152_sum_not_100": 0, "c1152_invalid": 0,
    }
    with open(path, newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        result["columns"] = reader.fieldnames or []
        lower = {column.lower(): column for column in result["columns"]}
        for required in ("a0010", "a0020", "a0030"):
            if required not in lower:
                result["missing_required"].append(required)
        p8 = [lower.get("c1150_" + str(i)) for i in range(1, 9)]
        p10 = [lower.get("c1152_" + str(i)) for i in range(1, 11)]
        for row in reader:
            result["rows"] += 1
            country = row.get(lower.get("a0020", "a0020"), "")
            wave = row.get(lower.get("a0030", "a0030"), "")
            if wave:
                result["waves"][wave] = result["waves"].get(wave, 0) + (1 if country == "FR" else 0)
            if country != "FR":
                continue
            result["france_rows"] += 1
            if any(column and row.get(column, "") not in ("", None) for column in p8):
                result["c1150_nonempty"] += 1
            if any(column and row.get(column, "") not in ("", None) for column in p10):
                result["c1152_nonempty"] += 1
                try:
                    values = [float(row[column]) for column in p10]
                    if len(values) != 10 or any(not math.isfinite(v) or v < 0 or v > 100 for v in values):
                        result["c1152_invalid"] += 1
                    elif abs(sum(values) - 100) > 0.02:
                        result["c1152_sum_not_100"] += 1
                except (TypeError, ValueError):
                    result["c1152_invalid"] += 1
    return result


def run(config, root=None):
    root = pathlib.Path(root or pathlib.Path(__file__).resolve().parents[1]).resolve()
    config_path = pathlib.Path(config)
    if not config_path.is_absolute():
        config_path = (root / config_path).resolve()
    if not config_path.is_file():
        raise FileNotFoundError(f"configuration file not found: {config_path}")

    cfg = load_simple_yaml(config_path)
    variables_value = cfg.get("variables_config", "config/variables.yml")
    variables_path = _resolve_from_root(root, variables_value)
    variables = load_simple_yaml(variables_path) if variables_path.is_file() else {}
    raw = _resolve_from_root(root, cfg.get("raw_dir", "data/raw"))
    output_root = _resolve_from_root(root, cfg.get("output_dir", "outputs"))
    bins_path = _resolve_from_root(root, cfg.get("probability_bins_config", "config/probability_bins.yml"))
    timestamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out = output_root / timestamp
    suffix = 1
    while out.exists():
        out = output_root / f"{timestamp}-{suffix}"
        suffix += 1
    out.mkdir(parents=True, exist_ok=False)

    files = sorted(path for path in raw.rglob("*") if path.is_file()) if raw.exists() else []
    manifest = {
        "status": "blocked", "reason": None, "run_root": str(out),
        "config_path": str(config_path), "files": [], "config": cfg,
        "variables": variables, "audits": [],
    }
    for path in files:
        try:
            relative = str(path.relative_to(root))
        except ValueError:
            relative = str(path)
        manifest["files"].append({"path": relative, "sha256": sha256(path), "bytes": path.stat().st_size})
        if path.suffix.lower() == ".csv":
            manifest["audits"].append(audit_csv(path))

    bins_text = bins_path.read_text(encoding="utf-8") if bins_path.is_file() else ""
    if not files:
        manifest["reason"] = f"Aucun fichier source trouvé dans {raw}."
    elif cfg.get("analysis_mode") == "post_wave31_c1152_only" and "native_c1152_validated: true" in bins_text.lower():
        manifest["status"] = "analysis_ready"
        manifest["reason"] = (
            "Audit initial terminé ; l'instrument C1152 est déclaré validé pour "
            "l'analyse post-vague 31. Aucune estimation ni validation prédictive "
            "n'a été exécutée par cette commande."
        )
    elif "validated: true" not in bins_text.lower():
        manifest["status"] = "inputs_audited"
        manifest["reason"] = "Fichiers inventoriés ; la table de recodage nécessaire n'est pas validée."
    else:
        manifest["status"] = "analysis_ready"
        manifest["reason"] = (
            "Entrées auditées et prérequis de recodage présents ; les étapes "
            "d'analyse doivent encore être exécutées séparément."
        )

    (out / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    (out / "run_status.txt").write_text(manifest["status"] + "\\n" + manifest["reason"] + "\\n", encoding="utf-8")
    print(json.dumps(manifest, ensure_ascii=False, indent=2))
    return 2 if manifest["status"] == "blocked" else 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True, help="Path to the study configuration file")
    parser.add_argument("command", choices=["run", "audit"])
    arguments = parser.parse_args()
    sys.exit(run(arguments.config))
