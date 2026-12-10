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
    bg=pd.read_csv(BG,usecols=[ID,COUNTRY],dtype=str,low_memory=False)
    bg[ID]=bg[ID].map(clean_id)
    if bg[ID].duplicated().any(): raise ValueError("Duplicate A0010 IDs in current Background CSV")
    bg_country=bg[COUNTRY].astype("string").str.strip().replace({"GR":"EL"})
    current={str(k):int(v) for k,v in bg.assign(_country=bg_country).groupby("_country")[ID].nunique().items()}
    current["All countries"]=int(bg[ID].nunique())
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
      "repository_archive_file":str(repo_path.relative_to(ROOT)),
      "repository_archive_sha256":repo_meta["sha256"],
      "repository_published_counts":repo_meta["counts"],
      "current_background_file":str(BG.relative_to(ROOT)),
      "current_background_sha256":sha(BG),
      "current_background_counts":current,
      "current_minus_latest_total":current["All countries"]-latest["counts"]["All countries"],
      "current_minus_latest_by_country":compare(latest),
      "current_minus_repository_metadata_total":current["All countries"]-repo_meta["counts"]["All countries"],
      "current_minus_repository_metadata_by_country":compare(repo_meta),
      "missing_country_rows":int(bg[COUNTRY].isna().sum()),
      "duplicate_a0010_ids":int(bg[ID].duplicated().sum()),
      "interpretation":"The current raw Background CSV is compared with both the repository metadata snapshot and the latest official ECB metadata archive downloaded during this workflow. A remaining difference must be interpreted using the official scope and release notes; no cause is assigned solely from counts."
    }
    out=(ROOT/args.out).resolve();out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding="utf-8")
    print(json.dumps({"status":report["status"],"current":current["All countries"],
      "latest_metadata":latest["counts"]["All countries"],
      "difference":report["current_minus_latest_total"],"latest_file":str(latest_path)},indent=2))
if __name__=="__main__":main()
