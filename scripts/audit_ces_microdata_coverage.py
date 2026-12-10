#!/usr/bin/env python3
"""Aggregate-only CES microdata coverage audit; never exports respondent rows."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
FILES = [
    "ecb.CES_data_2022_monthly.en.csv",
    "ecb.CES_data_2023_monthly.en.csv",
    "ecb.CES_data_2024_monthly.en.csv",
    "ecb.CES_data_2025_monthly.en.csv",
    "ecb.CES_data_2026_monthly.en.csv",
    "ecb.CES_data_2026_quarterly.en.csv",
    "ecb.CES_data_background.en.csv",
]
CORE = ["a0010", "a0020", "a0030", "wgt", "wgt_q", "b7040_quintile",
        "b7040_quintile_q", "a1010_age_prec", "a1010_age_prec_q",
        "emp_status", "emp_status_q", "emp_status_b",
        "c1120", "c3010", "c3110", "c3210", "c3220", "c6020", "c6120",
        "b4020", "b4050", "b4100", "b4150", "b5010", "b5020", "b5030",
        "b5040", "b5050"]
BIN_PREFIXES = ("c1150_", "c1152_", "c3250_", "c3251_")
CHUNK = 50000

def sha256(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for b in iter(lambda:f.read(1024*1024), b""): h.update(b)
    return h.hexdigest()

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--out",default="outputs/psychobusiness_ces_microdata_coverage.json")
    args=ap.parse_args()
    report={"status":"incomplete","scope":"aggregate-only coverage and data-quality diagnostics; no respondent-level records exported",
            "files":[],"privacy_note":"Only aggregate counts, codebook-level value frequencies, hashes and schema are written. No respondent IDs or row-level data are exported.",
            "limitations":["Coverage diagnostics do not establish construct validity or measurement invariance.",
                          "Survey-round to calendar-time mapping must be verified against official fieldwork documentation.",
                          "This audit does not perform factor analysis, ACM, clustering or index construction."]}
    for name in FILES:
        p=RAW/name
        if not p.exists():
            report["files"].append({"file":name,"status":"missing"})
            continue
        header=pd.read_csv(p,nrows=0).columns.tolist()
        candidates=[c for c in header if c in CORE or c.startswith(BIN_PREFIXES)]
        usecols=[c for c in ["a0010","a0020","a0030","wgt","wgt_q"] if c in header]
        usecols += [c for c in candidates if c not in usecols]
        # Aggregate per country x round and per-variable valid counts in bounded chunks.
        totals={c:{"nonblank":0,"blank":0,"negative_codes":{},"values":{}} for c in candidates}
        groups={}
        row_count=0
        id_key_dupes=0
        seen_keys=set()
        for chunk in pd.read_csv(p,usecols=usecols,dtype=str,chunksize=CHUNK,low_memory=False):
            row_count += len(chunk)
            for c in candidates:
                s=chunk[c].astype("string").str.strip()
                s=s.replace({"":pd.NA,"nan":pd.NA,"NaN":pd.NA,"None":pd.NA})
                blank=s.isna() | s.isin(["","nan","NaN","None"])
                nonblank=int((~blank).sum())
                totals[c]["nonblank"]+=nonblank
                totals[c]["blank"]+=int(blank.sum())
                if nonblank:
                    present=s[~blank]
                    vc=present.value_counts(dropna=True)
                    dest=totals[c]["values"]
                    for k,v in vc.items():
                        # Cap frequency maps; explicitly mark the cap below.
                        if len(dest)<80 or str(k) in dest: dest[str(k)]=dest.get(str(k),0)+int(v)
                    neg=present[present.str.match(r"^-\\d+(?:\\.\\d+)?$",na=False)].value_counts()
                    for k,v in neg.items():
                        nk=str(k); totals[c]["negative_codes"][nk]=totals[c]["negative_codes"].get(nk,0)+int(v)
            if "a0020" in chunk.columns:
                country=chunk["a0020"].fillna("NA").astype(str)
                wave=chunk["a0030"].fillna("NA").astype(str) if "a0030" in chunk.columns else pd.Series(["NA"]*len(chunk),index=chunk.index)
                frame=pd.DataFrame({"country":country,"wave":wave})
                if "a0010" in chunk.columns:
                    frame["id"]=chunk["a0010"].fillna("NA").astype(str)
                for (co,wa),idx in frame.groupby(["country","wave"],dropna=False).groups.items():
                    key=f"{co}|{wa}"
                    entry=groups.setdefault(key,{"country":str(co),"wave":str(wa),"n":0,"id_unique":set(),
                        "variable_nonblank":{c:0 for c in candidates},"sum_w":0.0,"sum_w2":0.0})
                    entry["n"]+=len(idx)
                    if "id" in frame.columns:
                        entry["id_unique"].update(frame.loc[idx,"id"].unique().tolist())
                    for var in candidates:
                        if var in chunk.columns:
                            sv=chunk.loc[idx,var].astype("string").str.strip()
                            entry["variable_nonblank"][var]+=int((sv.notna() & ~sv.isin(["","nan","NaN","None"])).sum())
                    weight_col="wgt_q" if "wgt_q" in chunk.columns else ("wgt" if "wgt" in chunk.columns else None)
                    if weight_col:
                        weights=pd.to_numeric(chunk.loc[idx,weight_col],errors="coerce").dropna()
                        entry["sum_w"]+=float(weights.sum())
                        entry["sum_w2"]+=float((weights**2).sum())
        variable_report={}
        for c,v in totals.items():
            variable_report[c]={"nonblank_n":v["nonblank"],"blank_n":v["blank"],
                "blank_pct":round(100*v["blank"]/row_count,4) if row_count else None,
                "distinct_values_captured":len(v["values"]),
                "value_counts_truncated_at_80":len(v["values"])>=80,
                "negative_code_counts":dict(sorted(v["negative_codes"].items())),
                "value_counts":dict(sorted(v["values"].items(),key=lambda x:(-x[1],x[0]))[:80])}
        group_report=[]
        for key,g in sorted(groups.items()):
            # Number of distinct IDs is a diagnostic only; IDs themselves are discarded.
            effective_n=(g["sum_w"]**2/g["sum_w2"]) if g["sum_w2"]>0 else None
            group_report.append({"country":g["country"],"wave":g["wave"],"n_rows":g["n"],
                "n_distinct_ids":len(g["id_unique"]) if g["id_unique"] else None,
                "effective_n_from_weights":round(effective_n,2) if effective_n is not None else None,
                "variable_nonblank_n":g["variable_nonblank"]})
        report["files"].append({"file":name,"status":"audited","sha256":sha256(p),
            "n_rows":row_count,"n_columns":len(header),"columns":header,
            "candidate_variables":candidates,"variable_coverage":variable_report,
            "country_wave_counts":group_report})
    report["status"]="aggregate_coverage_audited" if any(x.get("status")=="audited" for x in report["files"]) else "blocked_no_microdata_files"
    out=ROOT/args.out; out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps({"status":report["status"],"files_audited":sum(x.get("status")=="audited" for x in report["files"]),
                      "rows_scanned":sum(x.get("n_rows",0) for x in report["files"]),"output":str(out.relative_to(ROOT))}))
if __name__=="__main__": main()
