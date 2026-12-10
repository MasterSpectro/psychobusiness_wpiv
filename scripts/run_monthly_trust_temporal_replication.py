#!/usr/bin/env python3
"""Temporal replication of the CES institutional trust block across waves 74, 77, 80."""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/"data"/"raw"/"ecb.CES_data_2026_monthly.en.csv"
WAVES=["74","77","80"];COUNTRY="a0020";ROUND="a0030";WEIGHT="wgt"
ITEMS=["c8011_1","c8011_2","c8011_3","c8011_4","c8011_5"];ORDER=[str(i) for i in range(11)]
DROP={"-888","-666","-777","-555","-999"}
def clean(v):
 if pd.isna(v):return pd.NA
 s=str(v).strip()
 try:
  f=float(s)
  if np.isfinite(f) and f.is_integer():return str(int(f))
 except (ValueError,TypeError):pass
 return s
def fit(x,w,label):
 n=len(x);w=np.asarray(w,float);sw=w.sum()
 ranked=[]
 for v in ITEMS:
  counts={lev:float(w[x[v].eq(lev).to_numpy()].sum()) for lev in ORDER}
  cum=0.;mapping={}
  for lev in ORDER:
   cw=counts[lev];mapping[lev]=(cum+cw/2)/sw;cum+=cw
  ranked.append(x[v].map(mapping).to_numpy(float))
 z=np.column_stack(ranked);mu=(z*w[:,None]).sum(axis=0)/sw
 centered=z-mu;var=(w[:,None]*centered**2).sum(axis=0)/sw
 if np.any(var<=0):raise ValueError(f"{label}: zero variance")
 std=centered/np.sqrt(var);corr=(std*w[:,None]).T@std/sw
 vals,vecs=np.linalg.eigh(corr);ix=np.argsort(vals)[::-1];vals=vals[ix];vecs=vecs[:,ix]
 k=len(ITEMS);rbar=float((corr.sum()-k)/(k*(k-1)))
 alpha=float(k*rbar/(1+(k-1)*rbar))
 return {"sample":label,"n":n,"status":"ok","alpha":round(alpha,6),
  "mean_interitem_correlation":round(rbar,6),
  "eigenvalues":[round(float(v),8) for v in vals],
  "explained_variance_pct":[round(float(v/vals.sum()*100),5) for v in vals],
  "pc1_contributions_pct":{v:round(float(vecs[i,0]**2*100),5) for i,v in enumerate(ITEMS)},
  "correlation_matrix":np.round(corr,6).tolist()}
def main():
 use=[COUNTRY,ROUND,WEIGHT]+ITEMS;cols=pd.read_csv(RAW,nrows=0).columns.tolist()
 if sorted(set(use)-set(cols)):raise ValueError("Missing required trust variables or design fields")
 raw=pd.read_csv(RAW,usecols=use,dtype=str,low_memory=False)
 raw[ROUND]=raw[ROUND].map(clean);raw[COUNTRY]=raw[COUNTRY].astype("string").str.strip()
 raw[WEIGHT]=pd.to_numeric(raw[WEIGHT],errors="coerce")
 for v in ITEMS:
  raw[v]=raw[v].map(clean)
  unexpected=sorted(set(raw[v].dropna().unique())-set(ORDER)-DROP)
  if unexpected:raise ValueError(f"{v}: unexpected values {unexpected}")
  raw[f"{v}_dk"]=raw[v].eq("-999")
  raw[v]=raw[v].replace(list(DROP),pd.NA)
 models=[]
 for wave in WAVES:
  r=raw.loc[raw[ROUND].eq(wave)].copy()
  ok=r[ITEMS].notna().all(axis=1)&r[WEIGHT].gt(0)&r[COUNTRY].notna()
  x=r.loc[ok,ITEMS].reset_index(drop=True);w=r.loc[ok,WEIGHT].to_numpy(float)
  m=fit(x,w,f"wave_{wave}_weighted")
  m.update({"wave":wave,"raw_n":int(len(r)),"complete_case_pct":round(100*len(x)/len(r),5),
   "dk_counts":{v:int(r[f"{v}_dk"].sum()) for v in ITEMS},
   "dk_rows_any":int(r[[f"{v}_dk" for v in ITEMS]].any(axis=1).sum()),
   "countries":sorted([str(v) for v in r.loc[ok,COUNTRY].unique()])})
  models.append(m)
 ref=next(m for m in models if m["wave"]=="80")
 tri=np.triu_indices(len(ITEMS),1)
 comparisons=[]
 for m in models:
  if m["wave"]=="80":continue
  a=np.array(ref["correlation_matrix"])[tri];b=np.array(m["correlation_matrix"])[tri]
  pa=np.array([ref["pc1_contributions_pct"][v] for v in ITEMS])
  pb=np.array([m["pc1_contributions_pct"][v] for v in ITEMS])
  comparisons.append({"wave":m["wave"],"correlation_matrix_upper_triangle_r":round(float(np.corrcoef(a,b)[0,1]),6),
   "mean_absolute_correlation_difference":round(float(np.mean(np.abs(a-b))),6),
   "pc1_contribution_profile_r":round(float(np.corrcoef(pa,pb)[0,1]),6)})
 report={"status":"monthly_institutional_trust_temporal_replication","waves":WAVES,"reference_wave":"80",
  "items":ITEMS,"models":models,"comparisons_to_wave80":comparisons,
  "guardrails":[
   "Trust items are fielded intermittently; only waves 74, 77 and 80 were analysed because the availability audit confirmed the full block there.",
   "Wave comparisons are repeated cross-sectional/panel replications and may include recurring respondents.",
   "Weighted midrank Spearman correlation is ordinal and does not establish measurement invariance.",
   "Alpha and PC1 dominance support internal coherence but do not prove validity or absence of item redundancy."
  ]}
 out=ROOT/"outputs"/"psychobusiness_monthly_trust_temporal_replication.json";out.parent.mkdir(exist_ok=True)
 out.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
 print(json.dumps({"status":report["status"],"waves":len(models),"complete_cases":{m["wave"]:m["n"] for m in models},"output":str(out.relative_to(ROOT))}))
if __name__=="__main__":main()
