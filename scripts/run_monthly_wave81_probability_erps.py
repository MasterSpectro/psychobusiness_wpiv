#!/usr/bin/env python3
"""Robust wave-81 probability features: mass-at-midpoint expectation + ERPS uncertainty."""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/"data"/"raw"/"ecb.CES_data_2026_monthly.en.csv"
WAVE="81";COUNTRY="a0020";ROUND="a0030";WEIGHT="wgt"
FAMILIES={"price":[f"c1152_{i}" for i in range(1,11)],
 "home_price":[f"c2151_{i}" for i in range(1,11)],
 "income":[f"c3251_{i}" for i in range(1,11)]}
ASC_SUFFIX=[10,9,8,7,6,5,4,3,2,1]
MID=np.array([-14.,-10.,-6.,-3.,-1.,1.,3.,6.,10.,14.])
K=10;ERPS_MAX=(K-1)/4
def fit_pca(df,w,label):
 n=len(df);w=np.asarray(w,float);sw=w.sum();x=df.to_numpy(float)
 mu=(x*w[:,None]).sum(axis=0)/sw;z=x-mu
 var=(w[:,None]*z**2).sum(axis=0)/sw
 if np.any(var<=0):raise ValueError(f"{label}: zero variance")
 z=z/np.sqrt(var);corr=(z*w[:,None]).T@z/sw
 vals,vecs=np.linalg.eigh(corr);ix=np.argsort(vals)[::-1];vals=vals[ix];vecs=vecs[:,ix];q=min(5,len(vals))
 return {"sample":label,"n":n,"status":"ok","eigenvalues":[round(float(v),8) for v in vals[:q]],
  "explained_variance_pct":[round(float(v/vals.sum()*100),5) for v in vals[:q]],
  "cumulative_first5_pct":round(float(vals[:q].sum()/vals.sum()*100),5),
  "feature_contributions_pct":{name:[round(float(v*v*100),5) for v in vecs[i,:q]] for i,name in enumerate(df.columns)},
  "correlation_matrix":np.round(corr,6).tolist()}
def main():
 cols=[c for a in FAMILIES.values() for c in a];use=[COUNTRY,ROUND,WEIGHT]+cols
 headers=pd.read_csv(RAW,nrows=0).columns.tolist()
 missing=sorted(set(use)-set(headers))
 if missing:raise ValueError(f"Missing columns {missing}")
 raw=pd.read_csv(RAW,usecols=use,dtype=str,low_memory=False)
 raw[ROUND]=raw[ROUND].astype(str).str.strip();raw=raw.loc[raw[ROUND].eq(WAVE)].copy().reset_index(drop=True)
 raw[COUNTRY]=raw[COUNTRY].astype("string").str.strip();raw[WEIGHT]=pd.to_numeric(raw[WEIGHT],errors="coerce")
 for c in cols:raw[c]=pd.to_numeric(raw[c],errors="coerce")
 features={};stats={}
 for fam in FAMILIES:
  mat=raw[[FAMILIES[fam][i-1] for i in ASC_SUFFIX]].to_numpy(float)
  complete=np.isfinite(mat).all(axis=1)
  in_range=((mat>=0)&(mat<=100)).all(axis=1)
  sums=mat.sum(axis=1)
  sum100=np.isclose(sums,100,atol=1e-8,rtol=0)
  valid=complete&in_range&sum100
  mam=np.full(len(raw),np.nan);erps=np.full(len(raw),np.nan)
  for ix in np.flatnonzero(valid):
   p=mat[ix]/100.
   mam[ix]=float(np.dot(p,MID))
   cdf=np.cumsum(p)[:-1]
   erps[ix]=float(np.sum(cdf*(1-cdf))/ERPS_MAX)
  features[f"{fam}_mean_mass_at_midpoint"]=mam
  features[f"{fam}_erps_uncertainty"]=erps
  two_nonadjacent=0
  for ix in np.flatnonzero(valid):
   nz=np.flatnonzero(mat[ix]>0)
   if len(nz)==2 and nz[1]-nz[0]>1:two_nonadjacent+=1
  stats[fam]={"raw_n":int(len(raw)),"complete_vectors":int(complete.sum()),
   "valid_sum100_0_100":int(valid.sum()),"invalid_or_incomplete":int((~valid).sum()),
   "two_nonadjacent_valid_vectors":int(two_nonadjacent)}
 df=pd.DataFrame(features)
 all_ok=df.notna().all(axis=1)&raw[WEIGHT].gt(0)&raw[COUNTRY].notna()
 x=df.loc[all_ok].reset_index(drop=True);w=raw.loc[all_ok,WEIGHT].to_numpy(float);country=raw.loc[all_ok,COUNTRY].reset_index(drop=True)
 weighted=fit_pca(x,w,"wave81_weighted_mam_erps")
 unweighted=fit_pca(x,np.ones(len(x)),"wave81_unweighted_mam_erps")
 rng=np.random.default_rng(20261210);half=np.zeros(len(x),bool)
 for code in sorted(country.unique()):
  ix=np.flatnonzero(country.eq(code).to_numpy());rng.shuffle(ix);half[ix[:len(ix)//2]]=True
 a=fit_pca(x.loc[half].reset_index(drop=True),w[half],"split_half_A_weighted")
 b=fit_pca(x.loc[~half].reset_index(drop=True),w[~half],"split_half_B_weighted")
 profiles=[]
 base=weighted["feature_contributions_pct"]
 for m in [a,b]:
  vals=[]
  for q in range(5):
   vals.append(round(float(np.corrcoef([base[k][q] for k in x.columns],[m["feature_contributions_pct"][k][q] for k in x.columns])[0,1]),6))
  profiles.append({"sample":m["sample"],"profile_correlations":vals})
 report={"status":"monthly_wave81_probability_mam_erps","wave":81,"raw_n":len(raw),
  "countries":sorted([str(v) for v in country.unique()]),"family_validity":stats,
  "all_three_families_valid_n":len(x),"all_three_families_valid_pct":round(100*len(x)/len(raw),5),
  "features":list(x.columns),"weighted_pca":weighted,"unweighted_pca":unweighted,
  "split_half_models":[a,b],"split_half_profile_comparisons":profiles,
  "methods":{
   "mass_at_midpoint_mean":"Sum of bin probability shares times bin midpoints; outer bins use width 4 and midpoints +/-14. This is a transparent MAM approximation, not a fitted continuous-distribution mean.",
   "erps_uncertainty":"Normalized Expected Ranked Probability Score entropy: sum over the nine cumulative probabilities P_k of P_k*(1-P_k), divided by maximum (K-1)/4=2.25 for K=10. It respects bin ordering and requires no within-bin distribution assumption.",
   "eligibility":"For both features, each family must be complete, every component in [0,100], and sum to 100. Unlike the ECB parametric fitting rule, ERPS is defined for sparse and multimodal valid histograms, including exactly two non-adjacent bins."
  },
  "guardrails":[
   "ERPS is an ordinal uncertainty measure from Kruger and Pavlova (2023); it does not require a parametric distribution fit.",
   "Mass-at-midpoint means remain approximate, especially for open-ended outer bins.",
   "The three probability families are separate subjective distributions; no raw bin shares are entered directly into PCA.",
   "This is a descriptive wave-81 analysis, not a validated psychological index."
  ]}
 out=ROOT/"outputs"/"psychobusiness_monthly_wave81_probability_erps.json";out.parent.mkdir(exist_ok=True)
 out.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
 print(json.dumps({"status":report["status"],"n":len(x),"countries":len(report["countries"]),"output":str(out.relative_to(ROOT))}))
if __name__=="__main__":main()
