#!/usr/bin/env python3
"""Aggregate-only CES coverage audit. Never exports respondent-level identifiers or rows."""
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
CORE = [
    "a0020", "a0030", "a1010_age_prec", "a1010_age_prec_q",
    "b7040_quintile", "b7040_quintile_q", "emp_status", "emp_status_q",
    "emp_status_b", "c1120", "c3010", "c3110", "c3210", "c3220",
    "c6020", "c6120", "b4020", "b4050", "b4100", "b4150",
    "b5010", "b5020", "b5030", "b5040", "b5050",
]
BIN_PREFIXES = ("c1150_", "c1152_", "c3250_", "c3251_")
CATEGORICAL = {
    "a0020", "a0030", "a1010_age_prec", "a1010_age_prec_q",
    "b7040_quintile", "b7040_quintile_q", "emp_status", "emp_status_q",
    "emp_status_b", "c3010", "c3110", "c3210", "b4020", "b4050",
    "b4100", "b4150", "b5010", "b5020", "b5030", "b5040", "b5050",
}
NUMERIC = {"c1120", "c3220", "c6020", "c6120"}
CHUNK = 50000
SPECIAL_CODES = {
    "b4020": {"-888"}, "b4050": {"-888"}, "b5010": {"-888"},
    "b5020": {"-888"}, "b5030": {"-888"}, "b5040": {"-888"}, "b5050": {"-888"},
    "c6020": {"-999", "-999.0"}, "c6120": {"-999", "-999.0"},
}

def sha256(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for b in iter(lambda:f.read(1024*1024), b""): h.update(b)
    return h.hexdigest()

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--out",default="outputs/psychobusiness_ces_microdata_coverage.json")
    args=ap.parse_args()
    report={
        "status":"incomplete",
        "scope":"aggregate-only coverage diagnostics; no respondent identifiers, identifier frequencies or row-level records exported",
        "files":[],
        "privacy_note":"Respondent IDs are used only in memory to count distinct respondents and assess panel overlap. They are never serialized.",
        "limitations":[
            "Coverage diagnostics do not establish construct validity or measurement invariance.",
            "Survey-round to calendar-time mapping must be verified against official fieldwork documentation.",
            "Special-value treatment is limited to codes documented in the current metadata audit; confirm each code against the final codebook before modeling.",
            "This audit does not perform factor analysis, ACM, clustering or index construction."
        ]
    }
    background_ids_for_join=set()
    background_country_for_join={}
    monthly_ids_for_join=set()
    monthly_country_for_join={}
    monthly_rows_for_join=0
    for name in FILES:
        p=RAW/name
        if not p.exists():
            report["files"].append({"file":name,"status":"missing"})
            continue
        header=pd.read_csv(p,nrows=0).columns.tolist()
        candidates=[c for c in header if c in CORE or c.startswith(BIN_PREFIXES)]
        # ID is read only for distinct-ID and overlap counts; it is deliberately not a candidate variable.
        keycols=[c for c in ["a0010","a0020","a0030","wgt","wgt_q"] if c in header]
        usecols=list(dict.fromkeys(keycols+[c for c in candidates if c not in keycols]))
        totals={c:{"nonblank":0,"blank":0,"special":{},"values":{},"num_n":0,"num_min":None,"num_max":None,"num_sum":0.0,"num_sum_sq":0.0} for c in candidates}
        groups={}
        row_count=0
        # Identifier integrity is summarized in memory only; no ID value is emitted.
        unique_ids=set()
        id_country_sets={}
        id_rows=0
        id_missing_rows=0
        for chunk in pd.read_csv(p,usecols=usecols,dtype=str,chunksize=CHUNK,low_memory=False):
            row_count += len(chunk)
            if "a0010" in chunk.columns:
                ids=chunk["a0010"].astype("string").str.strip()
                valid=ids.notna() & ~ids.isin(["","nan","NaN","None"])
                id_rows += int(valid.sum())
                id_missing_rows += int((~valid).sum())
                unique_ids.update(ids[valid].astype(str).unique().tolist())
                if "a0020" in chunk.columns:
                    pairs=pd.DataFrame({"id":ids[valid].astype(str),"country":chunk.loc[valid,"a0020"].astype("string").fillna("NA").astype(str)})
                    for ident, countries in pairs.groupby("id")["country"]:
                        id_country_sets.setdefault(ident,set()).update(countries.unique().tolist())
            for c in candidates:
                s=chunk[c].astype("string").str.strip()
                blank=s.isna() | s.isin(["","nan","NaN","None"])
                present=s[~blank]
                totals[c]["nonblank"]+=int(len(present))
                totals[c]["blank"]+=int(blank.sum())
                if c in SPECIAL_CODES and len(present):
                    for code,n in present[present.isin(SPECIAL_CODES[c])].value_counts().items():
                        totals[c]["special"][str(code)]=totals[c]["special"].get(str(code),0)+int(n)
                if c in CATEGORICAL and len(present):
                    freq=present.value_counts(dropna=True)
                    dest=totals[c]["values"]
                    for value,n in freq.items():
                        key=str(value)
                        if len(dest)<80 or key in dest:
                            dest[key]=dest.get(key,0)+int(n)
                if (c in NUMERIC or c.startswith(BIN_PREFIXES)) and len(present):
                    numeric=pd.to_numeric(present,errors="coerce")
                    if c in SPECIAL_CODES:
                        numeric=numeric[~present.isin(SPECIAL_CODES[c]).to_numpy()]
                    numeric=numeric.dropna()
                    if len(numeric):
                        t=totals[c]
                        t["num_n"]+=int(len(numeric))
                        mn=float(numeric.min()); mx=float(numeric.max())
                        t["num_min"]=mn if t["num_min"] is None else min(t["num_min"],mn)
                        t["num_max"]=mx if t["num_max"] is None else max(t["num_max"],mx)
                        t["num_sum"]+=float(numeric.sum())
                        t["num_sum_sq"]+=float((numeric**2).sum())
            if "a0020" in chunk.columns:
                country=chunk["a0020"].fillna("NA").astype(str)
                wave=chunk["a0030"].fillna("NA").astype(str) if "a0030" in chunk.columns else pd.Series(["NA"]*len(chunk),index=chunk.index)
                frame=pd.DataFrame({"country":country,"wave":wave})
                if "a0010" in chunk.columns:
                    frame["id"]=chunk["a0010"].fillna("NA").astype(str)
                for (co,wa),idx in frame.groupby(["country","wave"],dropna=False).groups.items():
                    key=f"{co}|{wa}"
                    entry=groups.setdefault(key,{"country":str(co),"wave":str(wa),"n":0,"ids":set(),"variable_nonblank":{c:0 for c in candidates},"sum_w":0.0,"sum_w2":0.0})
                    entry["n"]+=len(idx)
                    if "id" in frame.columns:
                        entry["ids"].update(frame.loc[idx,"id"].unique().tolist())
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
            item={
                "nonblank_n":v["nonblank"],"blank_n":v["blank"],
                "blank_pct":round(100*v["blank"]/row_count,4) if row_count else None,
                "documented_special_code_counts":dict(sorted(v["special"].items())),
                "valid_after_documented_special_codes_n":v["nonblank"]-sum(v["special"].values()),
            }
            if c in CATEGORICAL:
                item["category_counts_truncated_at_80"]=len(v["values"])>=80
                item["category_counts"]=dict(sorted(v["values"].items(),key=lambda x:(-x[1],x[0]))[:80])
            elif c in NUMERIC or c.startswith(BIN_PREFIXES):
                item["numeric_summary"]={
                    "n":v["num_n"],"min":v["num_min"],"max":v["num_max"],
                    "mean":round(v["num_sum"]/v["num_n"],6) if v["num_n"] else None,
                    "sd_population":round(max(0,v["num_sum_sq"]/v["num_n"]-(v["num_sum"]/v["num_n"])**2)**0.5,6) if v["num_n"] else None
                }
            variable_report[c]=item
        group_report=[]
        by_country={}
        for g in groups.values():
            effective_n=(g["sum_w"]**2/g["sum_w2"]) if g["sum_w2"]>0 else None
            group_report.append({
                "country":g["country"],"wave":g["wave"],"n_rows":g["n"],
                "n_distinct_ids":len(g["ids"]) if g["ids"] else None,
                "effective_n_from_weights":round(effective_n,2) if effective_n is not None else None,
                "variable_nonblank_n":g["variable_nonblank"]
            })
            by_country.setdefault(g["country"],[]).append(g)
        # Adjacent-round panel overlap is reported as counts only; no ID values leave memory.
        overlap=[]
        for co,items in by_country.items():
            items=sorted([x for x in items if x["wave"].isdigit()],key=lambda x:int(x["wave"]))
            for prev,nxt in zip(items,items[1:]):
                if int(nxt["wave"]) != int(prev["wave"])+1:
                    continue
                a,b=prev["ids"],nxt["ids"]
                if a and b:
                    inter=len(a & b)
                    overlap.append({"country":co,"wave_from":prev["wave"],"wave_to":nxt["wave"],
                        "n_shared_ids":inter,"retention_from_previous_pct":round(100*inter/len(a),2) if a else None,
                        "jaccard_pct":round(100*inter/len(a|b),2) if (a|b) else None})
        report["files"].append({
            "file":name,"status":"audited","sha256":sha256(p),"n_rows":row_count,
            "n_columns":len(header),"columns":header,"candidate_variables":candidates,
            "respondent_id_integrity":({
                "id_nonblank_rows":id_rows,
                "id_missing_rows":id_missing_rows,
                "n_distinct_ids":len(unique_ids),
                "duplicate_id_rows_beyond_first":max(0,id_rows-len(unique_ids)),
                "ids_linked_to_multiple_countries":sum(1 for countries in id_country_sets.values() if len(countries)>1)
            } if "a0010" in header else None),
            "variable_coverage":variable_report,"country_wave_counts":group_report,
            "adjacent_wave_panel_overlap":overlap
        })
        # Preserve only in-memory sets for aggregate Background-to-Monthly linkage diagnostics.
        if name == "ecb.CES_data_background.en.csv":
            background_ids_for_join = set(unique_ids)
            background_country_for_join = {ident: set(countries) for ident, countries in id_country_sets.items()}
        elif name.endswith("_monthly.en.csv"):
            monthly_rows_for_join += row_count
            monthly_ids_for_join.update(unique_ids)
            for ident, countries in id_country_sets.items():
                monthly_country_for_join.setdefault(ident, set()).update(countries)
    if background_ids_for_join:
        matched = background_ids_for_join & monthly_ids_for_join
        country_mismatch = 0
        monthly_multi_country = 0
        for ident in matched:
            bg_countries = background_country_for_join.get(ident, set())
            mo_countries = monthly_country_for_join.get(ident, set())
            if len(mo_countries) > 1:
                monthly_multi_country += 1
            if bg_countries and mo_countries and bg_countries.isdisjoint(mo_countries):
                country_mismatch += 1
        report["background_monthly_linkage"] = {
            "join_key_tested": "A0010 only; A0020 evaluated as a country-consistency check, not added to the key",
            "background_distinct_ids": len(background_ids_for_join),
            "monthly_rows_across_2022_2026": monthly_rows_for_join,
            "monthly_distinct_ids": len(monthly_ids_for_join),
            "monthly_ids_found_in_background": len(matched),
            "monthly_ids_not_found_in_background": len(monthly_ids_for_join - background_ids_for_join),
            "background_ids_not_observed_in_monthly_2022_2026": len(background_ids_for_join - monthly_ids_for_join),
            "monthly_ids_linked_to_multiple_countries": monthly_multi_country,
            "matched_ids_with_background_monthly_country_disagreement": country_mismatch,
            "monthly_id_match_rate_pct": round(100*len(matched)/len(monthly_ids_for_join), 4) if monthly_ids_for_join else None,
            "interpretation": "Counts only; Background is expected to be unique by A0010 and monthly observations repeat across waves. No respondent identifiers or individual linkage rows are exported."
        }
    report["status"]="aggregate_coverage_audited" if any(x.get("status")=="audited" for x in report["files"]) else "blocked_no_microdata_files"
    out=ROOT/args.out; out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps({"status":report["status"],"files_audited":sum(x.get("status")=="audited" for x in report["files"]),
        "rows_scanned":sum(x.get("n_rows",0) for x in report["files"]),"output":str(out.relative_to(ROOT))}))
if __name__=="__main__": main()
