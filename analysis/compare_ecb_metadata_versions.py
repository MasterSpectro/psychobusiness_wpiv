#!/usr/bin/env python3
"""Compare repository CES metadata counts with the latest official ECB metadata archive."""
from __future__ import annotations
import argparse,hashlib,json,sys
from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from analysis.psychobusiness_cca_descriptives import BG,ID,COUNTRY,clean_id

COUNTRIES={"AT","BE","DE","EL","ES","FI","FR","IE","IT","NL","PT"}
def sha(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def read_counts(path):
    xls=pd.ExcelFile(path,engine="openpyxl")
    selected=None
    for sheet in xls.sheet_names:
        raw=pd.read_excel(path,sheet_name=sheet,header=None,dtype=str,engine="openpyxl")
        if any(str(v).strip()=="All countries" for v in raw.iloc[:,0].dropna().tolist()):
            selected=(sheet,raw);break
    if selected is None:
        raise ValueError(f"No Background count sheet found in {path}; sheets={xls.sheet_names}")
    sheet,raw=selected
    counts={}
    for _,row in raw.iterrows():
        if len(row)<2: continue
        country=str(row.iloc[0]).strip()
        value=str(row.iloc[1]).strip()
        if (country=="All countries" or country in COUNTRIES) and value.isdigit():
            counts[country]=int(value)
    if "All countries" not in counts:
        raise ValueError(f"All countries total absent from {path}, sheet={sheet}")
    return {"sheet":sheet,"counts":counts,"sha256":sha(path)}
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--metadata-dir",required=True)
    ap.add_argument("--background-csv",required=True)
    ap.add_argument("--out",default="outputs/psychobusiness_current_metadata_reconciliation.json")
    args=ap.parse_args()
    latest_dir=Path(args.metadata_dir)
    candidates=list(latest_dir.rglob("*numobs*.xlsx"))
    if not candidates:
        candidates=list(latest_dir.rglob("*.xlsx"))
    if not candidates:
        raise FileNotFoundError(f"No xlsx files found under {latest_dir}")
    latest_path=next((p for p in candidates if "numobs" in p.name.lower()),candidates[0])
    repo_path=ROOT/"data/metadata/CES_microdata_numobs.xlsx"
    latest=read_counts(latest_path); repo_meta=read_counts(repo_path)
    def background_counts(path):
        data=pd.read_csv(path,usecols=[ID,COUNTRY],dtype=str,low_memory=False)
        data[ID]=data[ID].map(clean_id)
        if data[ID].duplicated().any(): raise ValueError(f"Duplicate A0010 IDs in {path}")
        codes=data[COUNTRY].astype("string").str.strip().replace({"GR":"EL"})
        counts={str(k):int(v) for k,v in data.assign(_country=codes).groupby("_country")[ID].nunique().items()}
        counts["All countries"]=int(data[ID].nunique())
        return {"path":str(path),"sha256":sha(path),"counts":counts,
                "missing_country_rows":int(data[COUNTRY].isna().sum()),
                "duplicate_a0010_ids":int(data[ID].duplicated().sum())}
    repo_bg=background_counts(BG)
    official_bg=background_counts(Path(args.background_csv))
    current=repo_bg["counts"]

    # Cross-check that current monthly respondents are contained in Background.
    monthly_files=[]
    for p in sorted((ROOT/"data/raw").glob("ecb.CES_data_20*_monthly.en.csv")):
        year=int(p.name.split("_")[2])
        if 2022 <= year <= 2026:
            monthly_files.append(p)
    if not monthly_files:
        raise FileNotFoundError("No 2022–2026 monthly CES files found.")
    monthly_parts=[]
    for p in monthly_files:
        z=pd.read_csv(p,usecols=[ID,COUNTRY],dtype=str,low_memory=False)
        z[ID]=z[ID].map(clean_id)
        z["_source_year"]=p.name.split("_")[2]
        monthly_parts.append(z)
    monthly=pd.concat(monthly_parts,ignore_index=True)
    monthly_country_sets=monthly.groupby(ID)[COUNTRY].agg(lambda s:set(str(v).strip().replace("GR","EL") for v in s.dropna()))
    monthly_ids=set(monthly_country_sets.index)
    bg_data=pd.read_csv(BG,usecols=[ID,COUNTRY],dtype=str,low_memory=False)
    bg_data[ID]=bg_data[ID].map(clean_id)
    bg_country_map=dict(zip(bg_data[ID],bg_data[COUNTRY].astype(str).str.strip().replace({"GR":"EL"})))
    missing_monthly_ids=monthly_ids-set(bg_country_map)
    country_mismatch_ids=[]
    for rid,codes in monthly_country_sets.items():
        if rid in bg_country_map and codes and bg_country_map[rid] not in codes:
            country_mismatch_ids.append(rid)
    monthly_reconciliation={
        "files":[p.name for p in monthly_files],
        "unique_monthly_ids_2022_2026":len(monthly_ids),
        "unique_monthly_ids_found_in_background":len(monthly_ids & set(bg_country_map)),
        "monthly_ids_missing_from_background":len(missing_monthly_ids),
        "monthly_ids_with_country_mismatch":len(country_mismatch_ids),
        "monthly_unique_ids_minus_metadata_total":len(monthly_ids)-latest["counts"]["All countries"],
    }
    def compare(meta):
        return {k:current.get(k,0)-v for k,v in meta["counts"].items() if k!="All countries"}
    report={
      "status":"completed_latest_official_metadata_comparison",
      "official_page":"https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/html/data_methodological.en.html",
      "official_page_displayed_release_date":"23 October 2026",
      "latest_archive_file":str(latest_path),
      "latest_archive_sha256":latest["sha256"],
      "latest_background_sheet":latest["sheet"],
      "latest_published_counts":latest["counts"],
      "monthly_background_consistency":monthly_reconciliation,
      "repository_archive_file":str(repo_path.relative_to(ROOT)),
      "repository_archive_sha256":repo_meta["sha256"],
      "repository_published_counts":repo_meta["counts"],
      "repository_background_file":str(BG.relative_to(ROOT)),
      "repository_background":repo_bg,
      "latest_official_background":official_bg,
      "repository_background_minus_latest_metadata_total":repo_bg["counts"]["All countries"]-latest["counts"]["All countries"],
      "repository_background_minus_latest_metadata_by_country":compare(latest),
      "official_background_minus_latest_metadata_total":official_bg["counts"]["All countries"]-latest["counts"]["All countries"],
      "official_background_minus_latest_metadata_by_country":{
          k:official_bg["counts"].get(k,0)-v for k,v in latest["counts"].items() if k!="All countries"},
      "repository_background_minus_official_background_total":repo_bg["counts"]["All countries"]-official_bg["counts"]["All countries"],
      "repository_background_minus_official_background_by_country":{
          k:repo_bg["counts"].get(k,0)-v for k,v in official_bg["counts"].items() if k!="All countries"},
      "interpretation":"The current raw Background CSV is compared with both the repository metadata snapshot and the latest official ECB metadata archive downloaded during this workflow. A remaining difference must be interpreted using the official scope and release notes; no cause is assigned solely from counts."
    }
    out=(ROOT/args.out).resolve();out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding="utf-8")
    print(json.dumps({"status":report["status"],"repository_background":repo_bg["counts"]["All countries"],
      "official_background":official_bg["counts"]["All countries"],
      "latest_metadata":latest["counts"]["All countries"],
      "repo_minus_metadata":report["repository_background_minus_latest_metadata_total"],
      "official_background_minus_metadata":report["official_background_minus_latest_metadata_total"],
      "repo_minus_official":report["repository_background_minus_official_background_total"],
      "latest_file":str(latest_path)},indent=2))
if __name__=="__main__":main()
