#!/usr/bin/env python3
"""WPIV CES audit, U_it/D_t^g construction and aggregate descriptives."""
from __future__ import annotations
import argparse, hashlib, json, math, platform, sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
BIN_COLS = [f"c1152_{i}" for i in range(1, 11)]
REQUIRED = ["a0010", "a0020", "a0030", "wgt"] + BIN_COLS
SPECIAL = {"-1", "-2", "-3", "-8", "-9", ""}
CHUNK_SIZE = 100_000
TOLERANCE_POINTS = 0.02

def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""): h.update(block)
    return h.hexdigest()

def load_yaml(path):
    with path.open(encoding="utf-8") as f:
        obj = yaml.safe_load(f) or {}
    if not isinstance(obj, dict): raise ValueError(f"Expected YAML mapping: {path}")
    return obj

def entropy_rows(p):
    terms = np.zeros_like(p, dtype=float)
    positive = p > 0
    terms[positive] = p[positive] * np.log(p[positive])
    return -terms.sum(axis=1) / math.log(p.shape[1])

def entropy_one(p):
    p = np.asarray(p, dtype=float)
    p = p[p > 0]
    return float(-np.sum(p * np.log(p)) / math.log(10)) if p.size else 0.0

def wave_month(wave):
    return str(pd.Period("2022-07", freq="M") + (int(wave) - 31))

def audit_and_features(raw_dir, out_dir, first_wave):
    files = sorted(raw_dir.glob("ecb.CES_data_*_monthly.en.csv"))
    if not files: raise FileNotFoundError(f"No CES monthly files found in {raw_dir}")
    acc = defaultdict(lambda: {"valid":0,"sumw":0.0,"sumw2":0.0,"sumwu":0.0,
                               "sumwpk":np.zeros(10),"u":[]})
    wave_fr = defaultdict(int)
    audits = []
    total_fr = 0
    for path in files:
        header = pd.read_csv(path, nrows=0).columns.str.lower().tolist()
        missing = sorted(set(REQUIRED)-set(header))
        item = {"file":str(path.relative_to(ROOT)),"sha256":sha256(path),
                "bytes":path.stat().st_size,"missing_required_columns":missing,
                "rows_scanned":0,"france_rows":0,"invalid_probability_rows":0,
                "invalid_weight_rows":0}
        if missing:
            item["status"]="blocked_missing_columns"; audits.append(item); continue
        nrows=nfr=0
        for chunk in pd.read_csv(path,usecols=REQUIRED,chunksize=CHUNK_SIZE,dtype=str,
                                 encoding="utf-8-sig",low_memory=False):
            nrows += len(chunk)
            fr=chunk.loc[chunk["a0020"].astype(str).str.upper().str.strip().eq("FR")].copy()
            nfr += len(fr)
            if fr.empty: continue
            waves=pd.to_numeric(fr["a0030"],errors="coerce")
            fr["__wave"]=waves
            fr=fr.loc[fr["__wave"].notna() & (fr["__wave"]>=first_wave)]
            if fr.empty: continue
            for col in BIN_COLS+["wgt"]:
                fr[col]=pd.to_numeric(fr[col].where(~fr[col].isin(SPECIAL)),errors="coerce")
            rawp=fr[BIN_COLS].to_numpy(dtype=float)
            weights=fr["wgt"].to_numpy(dtype=float)
            finite=np.isfinite(rawp).all(axis=1)
            range_bad=finite & ((rawp<0).any(axis=1)|(rawp>100).any(axis=1))
            sum_bad=finite & ~range_bad & (np.abs(rawp.sum(axis=1)-100)>TOLERANCE_POINTS)
            missing_bad=~finite
            weight_bad=~np.isfinite(weights)|(weights<=0)
            valid=~(missing_bad|range_bad|sum_bad|weight_bad)
            item["invalid_probability_rows"] += int((missing_bad|range_bad|sum_bad).sum())
            item["invalid_weight_rows"] += int(weight_bad.sum())
            if not valid.any(): continue
            probs=rawp[valid]/100.0
            u=entropy_rows(probs)
            valid_weights=weights[valid]
            valid_waves=fr["__wave"].to_numpy(dtype=float)[valid].astype(int)
            for wave in np.unique(valid_waves):
                m=valid_waves==wave
                a=acc[int(wave)]
                ww=valid_weights[m]; pp=probs[m]; uu=u[m]
                a["valid"]+=int(m.sum()); a["sumw"]+=float(ww.sum())
                a["sumw2"]+=float(np.square(ww).sum())
                a["sumwu"]+=float(np.dot(ww,uu))
                a["sumwpk"]+=np.sum(pp*ww[:,None],axis=0)
                a["u"].extend(uu.tolist())
        item["rows_scanned"]=nrows; item["france_rows"]=nfr; item["status"]="audited"
        audits.append(item); total_fr+=nfr

    # Exact French wave counts, including observations excluded from C1152 calculations.
    for path in files:
        header=pd.read_csv(path,nrows=0).columns.str.lower().tolist()
        if not {"a0020","a0030"}.issubset(header): continue
        for chunk in pd.read_csv(path,usecols=["a0020","a0030"],chunksize=CHUNK_SIZE,
                                 dtype=str,encoding="utf-8-sig"):
            fr=chunk.loc[chunk["a0020"].astype(str).str.upper().str.strip().eq("FR")]
            w=pd.to_numeric(fr["a0030"],errors="coerce")
            for wave,count in w[w>=first_wave].dropna().astype(int).value_counts().items():
                wave_fr[int(wave)]+=int(count)

    rows=[]
    for wave,a in sorted(acc.items()):
        if a["valid"]==0 or a["sumw"]<=0: continue
        pbar=a["sumwpk"]/a["sumw"]
        hbar=entropy_one(pbar)
        mean_u=a["sumwu"]/a["sumw"]
        d=hbar-mean_u
        if d < -1e-8: raise ArithmeticError(f"Negative D_t^g at wave {wave}: {d}")
        uvals=np.asarray(a["u"],dtype=float)
        rows.append({"wave":wave,"month":wave_month(wave),"n_france":wave_fr[wave],
          "n_valid_c1152":a["valid"],"n_excluded_c1152":wave_fr[wave]-a["valid"],
          "effective_n":a["sumw"]**2/a["sumw2"] if a["sumw2"] else 0,
          "weighted_mean_U_it":mean_u,"median_U_it_unweighted":float(np.median(uvals)),
          "sd_U_it_unweighted":float(np.std(uvals,ddof=1)) if len(uvals)>1 else 0,
          "H_weighted_mean_distribution":hbar,"D_group_jsd":max(0.0,d),
          **{f"weighted_p_bin_{i+1}":float(pbar[i]) for i in range(10)}})
    features=pd.DataFrame(rows)
    if features.empty: raise RuntimeError("No valid French C1152 observations.")
    features.to_csv(out_dir/"wave_features.csv",index=False)
    audit={"status":"passed" if all(x["status"]=="audited" for x in audits) else "blocked",
      "files":audits,"french_rows_all_waves":total_fr,
      "waves_analyzed":features["wave"].astype(int).tolist(),
      "first_wave":int(features.wave.min()),"last_wave":int(features.wave.max()),
      "instrument":"C1152","instrument_start_wave":first_wave,
      "probability_scale":"0-100 points converted to 0-1",
      "sum_tolerance_points":TOLERANCE_POINTS,
      "special_codes_excluded":sorted(SPECIAL - {""})},
      "note":"C1150 is not pooled with C1152; only waves at or after first_wave are analyzed."}
    (out_dir/"data_audit.json").write_text(json.dumps(audit,indent=2,ensure_ascii=False),encoding="utf-8")
    return audit,features

def align_hicp(features,raw_dir,out_dir):
    path=raw_dir/"fr_hicp_annual_rate.csv"
    if not path.exists(): return {"status":"not_available","reason":"HICP file absent"}
    h=pd.read_csv(path,dtype=str,encoding="utf-8-sig")
    needed={"REF_AREA","FREQ","ICP_ITEM","TIME_PERIOD","OBS_VALUE"}
    if not needed.issubset(h.columns):
        return {"status":"blocked","missing_columns":sorted(needed-set(h.columns))}
    h=h.loc[h.REF_AREA.eq("FR")&h.FREQ.eq("M")&h.ICP_ITEM.eq("000000"),["TIME_PERIOD","OBS_VALUE"]].copy()
    h["value"]=pd.to_numeric(h.OBS_VALUE,errors="coerce")
    h=h.dropna(subset=["value"]).drop_duplicates("TIME_PERIOD").set_index("TIME_PERIOD")["value"]
    out=features.copy()
    out["hicp_t"]=out.month.map(h)
    out["month_t_plus_12"]=(pd.PeriodIndex(out.month,freq="M")+12).astype(str)
    out["hicp_t_plus_12"]=out.month_t_plus_12.map(h)
    out.to_csv(out_dir/"wave_features_with_hicp.csv",index=False)
    return {"status":"passed","matched_t":int(out.hicp_t.notna().sum()),
            "matched_t_plus_12":int(out.hicp_t_plus_12.notna().sum()),
            "definition":"France HICP overall annual rate of change, monthly, t and t+12"}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--config",default="config/study.yml")
    ap.add_argument("--model-config",default="config/model_spec.yml")
    args=ap.parse_args()
    cfgpath=(ROOT/args.config).resolve(); modelpath=(ROOT/args.model_config).resolve()
    cfg=load_yaml(cfgpath); model=load_yaml(modelpath)
    raw=(ROOT/cfg.get("raw_dir","data/raw")).resolve()
    outroot=(ROOT/cfg.get("output_dir","outputs")).resolve()
    runid=datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out=outroot/runid; out.mkdir(parents=True,exist_ok=False)
    manifest={"project":"PSYCHOBUSINESS_WPIV","run_id":runid,
      "started_utc":datetime.now(timezone.utc).isoformat(),"python":sys.version,
      "platform":platform.platform(),"config_sha256":sha256(cfgpath),
      "model_config_sha256":sha256(modelpath),"stages":{},
      "estimation":{"status":"blocked","reason":"Model specification is not frozen."}}
    try:
        audit,features=audit_and_features(raw,out,int(cfg.get("first_c1152_wave",31)))
        manifest["stages"]["data_audit"]=audit["status"]
        manifest["stages"]["U_it_and_D_gt"]="passed"
        cols=["weighted_mean_U_it","median_U_it_unweighted","sd_U_it_unweighted",
              "D_group_jsd","effective_n","n_valid_c1152"]
        desc={}
        for col in cols:
            s=pd.to_numeric(features[col],errors="coerce").dropna()
            desc[col]={"n_waves":int(s.size),"mean":float(s.mean()),
              "sd":float(s.std(ddof=1)) if s.size>1 else None,
              "min":float(s.min()),"max":float(s.max()),"median":float(s.median())}
        (out/"descriptive_statistics.json").write_text(json.dumps(desc,indent=2,ensure_ascii=False),encoding="utf-8")
        manifest["stages"]["descriptives"]="passed"
        manifest["stages"]["hicp_alignment"]=align_hicp(features,raw,out)
        if model.get("status")=="frozen" and model.get("freeze_version"):
            manifest["estimation"]={"status":"ready_for_review","reason":"Frozen specification found; model execution still requires validation gate."}
        else:
            manifest["estimation"]={"status":"blocked",
              "reason":"H1/H2 outcomes, forecast horizon, M0-M3 formulas, controls and inference are not frozen.",
              "blocking_items":model.get("blocking_items",[])}
        manifest["overall_status"]="PARTIAL_SUCCESS_MODEL_GATE_BLOCKED"
        return_code=0
    except Exception as exc:
        manifest["overall_status"]="FAILED"; manifest["error"]=f"{type(exc).__name__}: {exc}"
        raise
    finally:
        manifest["finished_utc"]=datetime.now(timezone.utc).isoformat()
        (out/"run_manifest.json").write_text(json.dumps(manifest,indent=2,ensure_ascii=False,default=str),encoding="utf-8")
        print(json.dumps(manifest,indent=2,ensure_ascii=False,default=str))
    return return_code

if __name__=="__main__":
    raise SystemExit(main())
