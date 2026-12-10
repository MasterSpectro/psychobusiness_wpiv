#!/usr/bin/env python3
"""Audit wave availability and response codes for the CES institutional trust block."""
import json
from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/"data"/"raw"/"ecb.CES_data_2026_monthly.en.csv"
ITEMS=["c8011_1","c8011_2","c8011_3","c8011_4","c8011_5"]
def clean(v):
 if pd.isna(v):return None
 s=str(v).strip()
 try:
  f=float(s)
  if f.is_integer():return str(int(f))
 except (ValueError,TypeError):pass
 return s
def main():
 use=["a0020","a0030","wgt"]+ITEMS
 raw=pd.read_csv(RAW,usecols=use,dtype=str,low_memory=False)
 raw["a0030"]=raw["a0030"].map(clean)
 out=[]
 for wave,g in raw.groupby("a0030",dropna=False):
  item={}
  for v in ITEMS:
   s=g[v].map(clean)
   vc=s.value_counts(dropna=False)
   item[v]={"nonblank_n":int(s.notna().sum()),"distinct_values":{str(k):int(n) for k,n in vc.items() if pd.notna(k)}}
  complete=g[ITEMS].apply(lambda c:c.map(clean).notna()).all(axis=1)
  out.append({"wave":str(wave),"rows":int(len(g)),"complete_n":int(complete.sum()),"items":item})
 report={"status":"monthly_trust_wave_coverage_audit","items":ITEMS,"waves":out}
 p=ROOT/"outputs"/"psychobusiness_monthly_trust_wave_coverage.json";p.parent.mkdir(exist_ok=True)
 p.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
 print(json.dumps({"status":report["status"],"waves":len(out),"output":str(p.relative_to(ROOT))}))
if __name__=="__main__":main()
