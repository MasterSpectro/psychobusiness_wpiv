#!/usr/bin/env python3
"""Weighted ordinal PCA and reliability diagnostics for CES institutional trust items."""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/"data"/"raw"/"ecb.CES_data_2026_monthly.en.csv"
WAVE="80"; COUNTRY="a0020"; ROUND="a0030"; WEIGHT="wgt"
ITEMS=["c8011_1","c8011_2","c8011_3","c8011_4","c8011_5"]
ORDER=[str(i) for i in range(11)]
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
 if n<500:return {"sample":label,"n":n,"status":"insufficient_n"}
 ranked=[]
 for v in ITEMS:
  s=x[v];counts={lev:float(w[s.eq(lev).to_numpy()].sum()) for lev in ORDER}
  cum=0.;mapping={}
  for lev in ORDER:
   cw=counts[lev];mapping[lev]=(cum+cw/2)/sw;cum+=cw
  ranked.append(s.map(mapping).to_numpy(float))
 z=np.column_stack(ranked);mu=(z*w[:,None]).sum(axis=0)/sw
 centered=z-mu;var=(w[:,None]*centered**2).sum(axis=0)/sw
 if np.any(var<=0):raise ValueError(f"{label}: constant trust item")
 std=centered/np.sqrt(var);corr=(std*w[:,None]).T@std/sw
 vals,vecs=np.linalg.eigh(corr);ix=np.argsort(vals)[::-1];vals=vals[ix];vecs=vecs[:,ix]
 k=len(ITEMS);rbar=float((corr.sum()-k)/(k*(k-1)))
 alpha=float(k*rbar/(1+(k-1)*rbar)) if (1+(k-1)*rbar)!=0 else None
 return {"sample":label,"n":n,"weight_sum":round(float(sw),5),"status":"ok",
  "eigenvalues":[round(float(v),8) for v in vals],
  "explained_variance_pct":[round(float(v/vals.sum()*100),5) for v in vals],
  "variable_contributions_pct":{v:[round(float(a*a*100),5) for a in vecs[i,:]] for i,v in enumerate(ITEMS)},
  "mean_interitem_correlation":round(rbar,6),"standardized_cronbach_alpha":round(alpha,6),
  "weighted_spearman_correlation_matrix":np.round(corr,6).tolist()}
def main():
 use=[COUNTRY,ROUND,WEIGHT]+ITEMS;cols=pd.read_csv(RAW,nrows=0).columns.tolist()
 if sorted(set(use)-set(cols)):raise ValueError(f"Missing columns {sorted(set(use)-set(cols))}")
 raw=pd.read_csv(RAW,usecols=use,dtype=str,low_memory=False)
 raw[ROUND]=raw[ROUND].map(clean);raw=raw.loc[raw[ROUND].eq(WAVE)].copy()
 raw[COUNTRY]=raw[COUNTRY].astype("string").str.strip();raw[WEIGHT]=pd.to_numeric(raw[WEIGHT],errors="coerce")
 for v in ITEMS:
  raw[v]=raw[v].map(clean)
  unexpected=sorted(set(raw[v].dropna().unique())-set(ORDER)-DROP)
  if unexpected:raise ValueError(f"{v}: unexpected values {unexpected}")
 special_counts={v:{code:int(raw[v].eq(code).sum()) for code in DROP if raw[v].eq(code).any()} for v in ITEMS}
 item_missing_n={v:int(raw[v].isna().sum()) for v in ITEMS}
 unknown_rows_any=int(raw[ITEMS].eq("-999").any(axis=1).sum())
 for v in ITEMS: raw[v]=raw[v].replace(list(DROP),pd.NA)
 ok=raw[ITEMS].notna().all(axis=1)&raw[COUNTRY].notna()&raw[WEIGHT].gt(0)
 x=raw.loc[ok,ITEMS].reset_index(drop=True);c=raw.loc[ok,COUNTRY].reset_index(drop=True);w=raw.loc[ok,WEIGHT].to_numpy(float)
 weighted=fit(x,w,"wave80_weighted_trust")
 unweighted=fit(x,np.ones(len(x)),"wave80_unweighted_trust")
 countries=[]
 for code in sorted(c.unique()):
  m=c.eq(code).to_numpy();countries.append(fit(x.loc[m].reset_index(drop=True),w[m],f"country_{code}_weighted"))
 rng=np.random.default_rng(20261210);half=np.zeros(len(x),bool)
 for code in sorted(c.unique()):
  ix=np.flatnonzero(c.eq(code).to_numpy());rng.shuffle(ix);half[ix[:len(ix)//2]]=True
 a=fit(x.loc[half].reset_index(drop=True),w[half],"split_half_A_weighted")
 b=fit(x.loc[~half].reset_index(drop=True),w[~half],"split_half_B_weighted")
 report={"status":"monthly_wave80_institutional_trust_block","wave":80,"raw_n":len(raw),"complete_case_n":len(x),
  "complete_case_pct":round(100*len(x)/len(raw),5),"countries":sorted([str(v) for v in c.unique()]),
  "items":ITEMS,"scale_order":ORDER,"special_code_counts":special_counts,
  "item_missing_n":item_missing_n,"unknown_rows_any_item":unknown_rows_any,
  "weighted":weighted,"unweighted":unweighted,"country_models":countries,"split_half_models":[a,b],
  "guardrails":[
   "Items are 0-10 ordered trust ratings and are analysed as a separate block.",
   "Weighted midrank Spearman PCA is ordinal sensitivity, not a polychoric latent-variable model.",
   "Standardized alpha is descriptive reliability, not proof of unidimensionality or construct validity.",
   "Country-specific and split-half fits are exploratory; formal measurement invariance is not tested."
  ]}
 out=ROOT/"outputs"/"psychobusiness_monthly_wave80_trust_block.json";out.parent.mkdir(exist_ok=True)
 out.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
 print(json.dumps({"status":report["status"],"raw_n":len(raw),"complete_case_n":len(x),"countries":len(report["countries"]),"output":str(out.relative_to(ROOT))}))
if __name__=="__main__":main()


# Reproducibility note: keep the five institutional trust items separate unless the ordinal measurement gate passes.
