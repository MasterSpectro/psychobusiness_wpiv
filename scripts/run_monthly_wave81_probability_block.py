#!/usr/bin/env python3
"""Wave-81 probabilistic expectation block: strict validity + transparent bin approximation."""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/"data"/"raw"/"ecb.CES_data_2026_monthly.en.csv"
WAVE="81"; COUNTRY="a0020"; ROUND="a0030"; WEIGHT="wgt"
FAMILIES={"price":[f"c1152_{i}" for i in range(1,11)],
 "home_price":[f"c2151_{i}" for i in range(1,11)],
 "income":[f"c3251_{i}" for i in range(1,11)]}
# Ordered from decrease >=12% to increase >=12%; outer bins use fixed width 4.
ASC_SUFFIX=[10,9,8,7,6,5,4,3,2,1]
MID=np.array([-14.,-10.,-6.,-3.,-1.,1.,3.,6.,10.,14.])
WIDTH=np.array([4.,4.,4.,2.,2.,2.,2.,4.,4.,4.])
def clean_num(s):
 return pd.to_numeric(s,errors="coerce")
def summarize_vector(p):
 total=float(np.sum(p));nz=np.flatnonzero(p>0)
 valid=bool(np.all(np.isfinite(p)) and np.all(p>=0) and np.all(p<=100) and abs(total-100)<1e-8)
 nonadjacent_two=(len(nz)==2 and nz[1]-nz[0]>1)
 eligible=valid and len(nz)>0 and not nonadjacent_two
 if not eligible:return None,{"valid":valid,"sum":total,"nonzero_bins":int(len(nz)),"two_nonadjacent":bool(nonadjacent_two)}
 prob=p/100.
 mean=float(np.sum(prob*MID))
 var=float(np.sum(prob*((MID-mean)**2+WIDTH**2/12)))
 sd=float(np.sqrt(max(var,0)))
 def quantile(q):
  cum=0.
  for i,pi in enumerate(prob):
   if pi>0 and q<=cum+pi+1e-12:
    return float(-16+np.sum(WIDTH[:i])+WIDTH[i]*(q-cum)/pi)
   cum+=pi
  return 16.0
 q25,q50,q75=(quantile(q) for q in (.25,.5,.75))
 entropy=float(-np.sum(prob[prob>0]*np.log(prob[prob>0]))/np.log(10))
 return {"mean_midpoint_uniform":mean,"sd_midpoint_uniform":sd,"q25_midpoint_uniform":q25,
  "median_midpoint_uniform":q50,"q75_midpoint_uniform":q75,"iqr_midpoint_uniform":q75-q25,
  "entropy_normalized":entropy,"nonzero_bins":int(len(nz))}, {"valid":valid,"sum":total,"nonzero_bins":int(len(nz)),"two_nonadjacent":False}
def fit_pca(df,w,label):
 n=len(df);p=df.shape[1];w=np.asarray(w,float);sw=w.sum()
 if n<500:return {"sample":label,"n":n,"status":"insufficient_n"}
 x=df.to_numpy(float);mu=(x*w[:,None]).sum(axis=0)/sw
 z=x-mu;var=(w[:,None]*z**2).sum(axis=0)/sw
 if np.any(var<=0):raise ValueError(f"{label}: zero variance feature")
 z=z/np.sqrt(var);corr=(z*w[:,None]).T@z/sw
 vals,vecs=np.linalg.eigh(corr);ix=np.argsort(vals)[::-1];vals=vals[ix];vecs=vecs[:,ix]
 k=min(5,p)
 return {"sample":label,"n":n,"weight_sum":round(float(sw),5),"status":"ok",
  "eigenvalues":[round(float(v),8) for v in vals[:k]],
  "explained_variance_pct":[round(float(v/vals.sum()*100),5) for v in vals[:k]],
  "cumulative_first5_pct":round(float(vals[:k].sum()/vals.sum()*100),5),
  "feature_contributions_pct":{name:[round(float(a*a*100),5) for a in vecs[i,:k]] for i,name in enumerate(df.columns)},
  "correlation_matrix":np.round(corr,6).tolist()}
def profile_corr(a,b,cols,axis):
 return float(np.corrcoef([a[k][axis] for k in cols],[b[k][axis] for k in cols])[0,1])
def main():
 vector_cols=[c for fam in FAMILIES.values() for c in fam]
 use=[COUNTRY,ROUND,WEIGHT]+vector_cols
 headers=pd.read_csv(RAW,nrows=0).columns.tolist()
 missing=sorted(set(use)-set(headers))
 if missing:raise ValueError(f"Missing columns: {missing}")
 raw=pd.read_csv(RAW,usecols=use,dtype=str,low_memory=False)
 raw[ROUND]=raw[ROUND].astype(str).str.strip()
 raw=raw.loc[raw[ROUND].eq(WAVE)].copy().reset_index(drop=True)
 raw[COUNTRY]=raw[COUNTRY].astype("string").str.strip()
 raw[WEIGHT]=pd.to_numeric(raw[WEIGHT],errors="coerce")
 for c in vector_cols:raw[c]=clean_num(raw[c])
 n=len(raw);family_stats={};features={}
 for fam,cols in FAMILIES.items():
  ordered=[f"{fam}_{i}" for i in range(1,11)]
  matrix=raw[[FAMILIES[fam][i-1] for i in ASC_SUFFIX]].to_numpy(float)
  valid_count=eligible_count=zero_count=nonadj_two_count=bad_range=0
  rows=[]
  for row in matrix:
   if not np.all(np.isfinite(row)):
    rows.append(None);continue
   stat,diag=summarize_vector(row)
   if diag["valid"]:valid_count+=1
   else:bad_range+=1
   if np.all(row==0):zero_count+=1
   if diag.get("two_nonadjacent"):nonadj_two_count+=1
   if stat is not None:eligible_count+=1
   rows.append(stat)
  family_stats[fam]={"raw_n":n,"complete_vectors":int(np.isfinite(matrix).all(axis=1).sum()),
   "valid_0_100_sum100":int(valid_count),"eligible_after_two_nonadjacent_rule":int(eligible_count),
   "zero_vectors":int(zero_count),"two_nonadjacent_vectors":int(nonadj_two_count),
   "invalid_range_or_sum":int(bad_range)}
  for metric in ["mean_midpoint_uniform","sd_midpoint_uniform","iqr_midpoint_uniform","entropy_normalized"]:
   features[f"{fam}_{metric}"]=[r[metric] if r is not None else np.nan for r in rows]
 feat=pd.DataFrame(features)
 all_ok=feat.notna().all(axis=1)&raw[WEIGHT].gt(0)&raw[COUNTRY].notna()
 x=feat.loc[all_ok].reset_index(drop=True);c=raw.loc[all_ok,COUNTRY].reset_index(drop=True);w=raw.loc[all_ok,WEIGHT].to_numpy(float)
 weighted=fit_pca(x,w,"wave81_weighted_probability_features")
 unweighted=fit_pca(x,np.ones(len(x)),"wave81_unweighted_probability_features")
 rng=np.random.default_rng(20261210);half=np.zeros(len(x),bool)
 for code in sorted(c.unique()):
  ix=np.flatnonzero(c.eq(code).to_numpy());rng.shuffle(ix);half[ix[:len(ix)//2]]=True
 a=fit_pca(x.loc[half].reset_index(drop=True),w[half],"split_half_A_weighted")
 b=fit_pca(x.loc[~half].reset_index(drop=True),w[~half],"split_half_B_weighted")
 comparisons=[]
 if weighted["status"]=="ok":
  base=weighted["feature_contributions_pct"]
  for m in [a,b]:
   if m["status"]=="ok":
    comparisons.append({"sample":m["sample"],"profile_correlations":[round(profile_corr(base,m["feature_contributions_pct"],list(x.columns),q),6) for q in range(5)]})
 report={"status":"monthly_wave81_probability_vector_block","wave":81,"raw_n":n,
  "countries":sorted([str(v) for v in c.unique()]),"family_validity":family_stats,
  "all_three_families_complete_eligible_n":len(x),"all_three_families_complete_eligible_pct":round(100*len(x)/n,5) if n else None,
  "features":list(x.columns),"weighted_pca":weighted,"unweighted_pca":unweighted,
  "split_half_models":[a,b],"split_half_profile_comparisons":comparisons,
  "method_note":"For multivariate feature construction, each probability bin is represented by its midpoint and a uniform-within-bin variance term. The outer bins are assigned width 4, consistent with the ECB guide's triangular-distribution support convention. The resulting means, SDs, quantiles and entropy are transparent bin-based approximations, NOT the ECB's official fitted triangular/generalised-beta moments.",
  "eligibility_note":"Vectors must be complete, each component in [0,100], sum exactly 100, and not consist of exactly two non-adjacent selected bins. The strict rule follows the ECB aggregate guide.",
  "guardrails":[
   "The bin-midpoint/uniform approximation is an alternative exploratory specification, not a replication of ECB official moments.",
   "Old 8-bin vectors are excluded; this pilot uses only the 10-bin wave-81 families.",
   "Zero vectors and invalid sums are excluded, never imputed.",
   "The probability vectors are compositional; PCA is applied only to derived summary features, not raw bin shares.",
   "No respondent-level feature records or scores are exported."
  ]}
 out=ROOT/"outputs"/"psychobusiness_monthly_wave81_probability_block.json";out.parent.mkdir(exist_ok=True)
 out.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
 print(json.dumps({"status":report["status"],"raw_n":n,"all_family_n":len(x),"output":str(out.relative_to(ROOT))}))
if __name__=="__main__":main()
