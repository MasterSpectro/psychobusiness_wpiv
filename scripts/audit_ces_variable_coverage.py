#!/usr/bin/env python3
"""Aggregate-only CES variable coverage audit by module, wave and country.

Reads released CES CSVs locally in CI. Never serializes respondent IDs or rows.
"""
from __future__ import annotations
import argparse, hashlib, json, re
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
SPECIAL = {"-888": "skipped", "-999": "dont_know", "-777": "not_applicable",
           "-666": "not_available", "-555": "refused"}

def module_of(name: str) -> str:
    n = name.lower()
    if "background" in n: return "background"
    if "quarter" in n or "_q" in n: return "quarterly"
    if "topical" in n or re.search(r"\b(cf|ho|lm|cb)\b", n): return "topical"
    if "ces_data" in n or "monthly" in n: return "monthly"
    return "unclassified"

def sha(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for b in iter(lambda:f.read(1024*1024), b""): h.update(b)
    return h.hexdigest()

def clean_col(s):
    x=s.astype("string").str.strip()
    return x.mask(x.str.lower().isin(["", "nan", "na", "n/a", "null", "none"]))

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--out", default="outputs/psychobusiness_ces_variable_coverage.json")
    args=ap.parse_args()
    files=sorted(RAW.glob("ecb.CES_data_*.csv"))
    if not files: raise FileNotFoundError(f"No CSV files in {RAW}")
    report={"status":"incomplete","scope":"aggregate-only; no respondent identifiers or row-level records exported",
            "files":[],"module_summary":{},"variables":[],"wave_coverage":[],"limitations":[
            "Availability means a column exists in a released CES file; non-missing rates are computed from observed cells.",
            "Background files have no A0030 wave field; their availability is reported at module/file level, not assigned an invented wave.",
            "Special codes are counted separately and are not treated as valid answers.",
            "The report does not establish measurement validity, questionnaire-universe equivalence or cross-country invariance.",
            "Files with different release dates may overlap; row counts must not be summed as unique respondents."
            ]}
    variable_acc={}
    module_files={}
    for path in files:
        mod=module_of(path.name)
        # Read as strings to preserve special codes and categorical labels.
        df=pd.read_csv(path,dtype="string",low_memory=False)
        rows=len(df); cols=list(df.columns)
        file_rec={"file":str(path.relative_to(ROOT)),"module":mod,"sha256":sha(path),
                  "rows":rows,"columns_detected":len(cols),"wave_min":None,"wave_max":None,
                  "waves":[]}
        module_files.setdefault(mod,[]).append(file_rec)
        wave_col=next((x for x in df.columns if x.lower()=="a0030"), None)
        if wave_col:
            waves=sorted({str(x) for x in clean_col(df[wave_col]).dropna().unique()},
                         key=lambda x: float(x) if re.fullmatch(r"-?\d+(\.\d+)?",x) else x)
            file_rec["waves"]=waves
            file_rec["wave_min"]=waves[0] if waves else None
            file_rec["wave_max"]=waves[-1] if waves else None
        # Per-variable full-file and wave summaries.
        for col in cols:
            s=clean_col(df[col]); n_valid=int(s.notna().sum())
            specials={code:int((s==code).sum()) for code in SPECIAL}
            n_special=sum(specials.values())
            valid=n_valid-n_special
            key=(mod,col)
            rec=variable_acc.setdefault(key,{"module":mod,"variable":col,"files":[],"rows":0,
                "nonblank":0,"valid":0,"special":{k:0 for k in SPECIAL},
                "file_presence":0,"wave_counts":{}})
            rec["files"].append(path.name); rec["rows"]+=rows
            rec["nonblank"]+=n_valid; rec["valid"]+=valid; rec["file_presence"]+=1
            for code,count in specials.items(): rec["special"][code]+=count
            if wave_col:
                wave=clean_col(df[wave_col])
                for w, idx in wave.groupby(wave, dropna=True).groups.items():
                    sw=s.loc[idx]; wn=len(sw)
                    wspecial={code:int((sw==code).sum()) for code in SPECIAL}
                    wnonblank=int(sw.notna().sum()); wvalid=wnonblank-sum(wspecial.values())
                    wr=rec["wave_counts"].setdefault(str(w),{"rows":0,"nonblank":0,"valid":0,
                         "special":{k:0 for k in SPECIAL}})
                    wr["rows"]+=wn; wr["nonblank"]+=wnonblank; wr["valid"]+=wvalid
                    for code,count in wspecial.items(): wr["special"][code]+=count
        report["files"].append(file_rec)
    for (mod,col),r in sorted(variable_acc.items()):
        denom=r["rows"]; r["files"]=sorted(set(r["files"]))
        r["file_presence"]=len(r["files"])
        r["nonblank_rate"]=r["nonblank"]/denom if denom else None
        r["valid_rate"]=r["valid"]/denom if denom else None
        r["special_rates"]={k:(v/denom if denom else None) for k,v in r["special"].items()}
        for w,wr in r["wave_counts"].items():
            wr["nonblank_rate"]=wr["nonblank"]/wr["rows"] if wr["rows"] else None
            wr["valid_rate"]=wr["valid"]/wr["rows"] if wr["rows"] else None
        report["variables"].append(r)
    for mod,recs in sorted(module_files.items()):
        report["module_summary"][mod]={"files":len(recs),
            "total_columns_detected":sum(x["columns_detected"] for x in recs),
            "distinct_variables_detected":len({v for m,v in variable_acc if m==mod}),
            "rows_by_file":{x["file"]:x["rows"] for x in recs},
            "wave_union":sorted({w for x in recs for w in x["waves"]},
              key=lambda x: float(x) if re.fullmatch(r"-?\d+(\.\d+)?",x) else x)}
    # Module x wave availability, with variable counts and aggregate row totals.
    for mod in sorted(module_files):
        waves=sorted({w for x in module_files[mod] for w in x["waves"]},
              key=lambda x: float(x) if re.fullmatch(r"-?\d+(\.\d+)?",x) else x)
        for w in waves:
            present=[v for (m,v),r in variable_acc.items() if m==mod and w in r["wave_counts"]]
            report["wave_coverage"].append({"module":mod,"wave":w,
                "variables_with_observations":len(present),"variables":sorted(present)})
    report["status"]="audited_aggregate_variable_coverage"
    out=ROOT/args.out; out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps({"status":report["status"],"files":len(files),
        "modules":{k:{"files":v["files"],"distinct_variables":v["distinct_variables_detected"],
                      "waves":len(v["wave_union"])} for k,v in report["module_summary"].items()},
        "variable_module_pairs":len(report["variables"]),"output":str(out.relative_to(ROOT))}))
if __name__=="__main__": main()

# Workflow trigger: aggregate-only audit remains isolated from WPIV.

# Re-run after correcting wave detection and CES-only input selection.
