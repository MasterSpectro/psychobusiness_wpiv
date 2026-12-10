#!/usr/bin/env python3
"""Ordinal sensitivity: weighted midrank Spearman PCA for Monthly wave 81."""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/"data"/"raw"/"ecb.CES_data_2026_monthly.en.csv"
WAVE="81"; COUNTRY="a0020"; ROUND="a0030"; WEIGHT="wgt"
ACTIVE=["c1010","c1110","c1210","c2110","c3010","c3110","c3210","c4010","c6010","c6110","c7010","c7111","c7121"]
# Ordered from lower to higher economic outcome/assessment using official labels.
ORDER={
 "c1010":["2","4","5","3","1"],"c1110":["2","4","5","3","1"],
 "c1210":["2","4","5","3","1"],"c2110":["2","4","5","3","1"],
 "c3010":["1","2","3","4","5"],"c3110":["1","2","3","4","5"],
 "c3210":["2","4","5","3","1"],"c4010":["2","3","1"],
 "c6010":["2","4","5","3","1"],"c6110":["2","4","5","3","1"],
 "c7010":["0","1"],"c7111":["1","2","3","4","5"],"c7121":["1","2","3","4","5"]
}
def clean(v):
 if pd.isna(v):return pd.NA
 s=str(v).strip()
 try:
  f=float(s)
  if np.isfinite(f) and f.is_integer():return str(int(f))
 except (ValueError,TypeError):pass
 return s
def weighted_midrank(series,weights,levels):
 counts={lev:float(weights[series.eq(lev).to_numpy()].sum()) for lev in levels}
 total=float(sum(counts.values()))
 if total<=0:raise ValueError("No positive weight in ordinal variable")
 out={};cum=0.0
 for lev in levels:
  cw=counts[lev];out[lev]=(cum+0.5*cw)/total;cum+=cw
 return series.map(out).to_numpy(float)
def fit(frame,weights,label):
 n=len(frame);w=np.asarray(weights,float)
 if n<500:return {"sample":label,"n":n,"status":"insufficient_n"}
 x=np.column_stack([weighted_midrank(frame[v],w,ORDER[v]) for v in ACTIVE])
 sw=w.sum();means=(x*w[:,None]).sum(axis=0)/sw
 centered=x-means
 var=(w[:,None]*centered**2).sum(axis=0)/sw
 if np.any(var<=0):raise ValueError(f"{label}: zero variance variable")
 z=centered/np.sqrt(var)
 corr=(z*w[:,None]).T@z/sw
 vals,vecs=np.linalg.eigh(corr);ix=np.argsort(vals)[::-1]
 vals=vals[ix];vecs=vecs[:,ix]
 contrib=(vecs**2)*100
 k=min(5,len(vals))
 return {"sample":label,"n":n,"weight_sum":round(float(sw),5),"status":"ok",
  "eigenvalues":[round(float(v),8) for v in vals[:k]],
  "explained_variance_pct":[round(float(v/vals.sum()*100),5) for v in vals[:k]],
  "cumulative_first5_pct":round(float(vals[:k].sum()/vals.sum()*100),5),
  "variable_contributions_pct":{v:[round(float(a),5) for a in contrib[i,:k]] for i,v in enumerate(ACTIVE)},
  "correlation_matrix":np.round(corr,6).tolist()}
def main():
 use=[COUNTRY,ROUND,WEIGHT]+ACTIVE
 cols=pd.read_csv(RAW,nrows=0).columns.tolist()
 if sorted(set(use)-set(cols)):raise ValueError(f"Missing columns {sorted(set(use)-set(cols))}")
 raw=pd.read_csv(RAW,usecols=use,dtype=str,low_memory=False)
 raw[ROUND]=raw[ROUND].map(clean);raw=raw.loc[raw[ROUND].eq(WAVE)].copy()
 raw[COUNTRY]=raw[COUNTRY].astype("string").str.strip();raw[WEIGHT]=pd.to_numeric(raw[WEIGHT],errors="coerce")
 for v in ACTIVE:
  raw[v]=raw[v].map(clean)
  unexpected=sorted(set(raw[v].dropna().unique())-set(ORDER[v]))
  if unexpected:raise ValueError(f"{v}: undocumented categories {unexpected}")
 ok=raw[ACTIVE].notna().all(axis=1)&raw[COUNTRY].notna()&raw[WEIGHT].gt(0)
 x=raw.loc[ok,ACTIVE].reset_index(drop=True);c=raw.loc[ok,COUNTRY].reset_index(drop=True);w=raw.loc[ok,WEIGHT].to_numpy(float)
 weighted=fit(x,w,"wave81_weighted_ordinal_rank_pca")
 unweighted=fit(x,np.ones(len(x)),"wave81_unweighted_ordinal_rank_pca")
 countries=[]
 for code in sorted(c.unique()):
  m=c.eq(code).to_numpy();countries.append(fit(x.loc[m].reset_index(drop=True),w[m],f"country_{code}_weighted"))
 rng=np.random.default_rng(20261210);half=np.zeros(len(x),bool)
 for code in sorted(c.unique()):
  ix=np.flatnonzero(c.eq(code).to_numpy());rng.shuffle(ix);half[ix[:len(ix)//2]]=True
 a=fit(x.loc[half].reset_index(drop=True),w[half],"split_half_A_weighted")
 b=fit(x.loc[~half].reset_index(drop=True),w[~half],"split_half_B_weighted")
 report={"status":"monthly_wave81_ordinal_rank_pca_sensitivity","wave":81,"seed":20261210,
  "n":len(x),"countries":sorted([str(v) for v in c.unique()]),"active_variables":ACTIVE,
  "ordinal_category_order":ORDER,"weighted":weighted,"unweighted":unweighted,
  "country_models":countries,"split_half_models":[a,b],
  "guardrails":[
   "This is a weighted midrank Spearman PCA sensitivity, not a polychoric factor model.",
   "Ordinal order is assigned from official response labels; the 5-category increase/decrease items are ordered from decrease-a-lot through no-change to increase-a-lot.",
   "The 0/1 liquidity item is treated as binary ordinal.",
   "PCA of rank-transformed responses is not directly interchangeable with nominal MCA.",
   "The analysis is exploratory and does not establish construct validity, causal effects or a score."
  ]}
 out=ROOT/"outputs"/"psychobusiness_monthly_wave81_ordinal_rank_pca.json";out.parent.mkdir(exist_ok=True)
 out.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
 print(json.dumps({"status":report["status"],"n":len(x),"countries":len(report["countries"]),"output":str(out.relative_to(ROOT))}))
if __name__=="__main__":main()
