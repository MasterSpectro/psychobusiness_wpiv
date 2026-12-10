#!/usr/bin/env python3
"""Cross-block association pilot: Background behaviours vs wave-81 economic expectations."""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

ROOT=Path(__file__).resolve().parents[1]
BG=ROOT/"data"/"raw"/"ecb.CES_data_background.en.csv"
MO=ROOT/"data"/"raw"/"ecb.CES_data_2026_monthly.en.csv"
WAVE="81";ID="a0010";COUNTRY="a0020";ROUND="a0030";WEIGHT="wgt"
BGV=["b4010","b4020","b4050","b4100","b4150","b5010","b5020","b5030","b5040","b5050"]
FAMILIES={"price":[f"c1152_{i}" for i in range(1,11)],
 "home_price":[f"c2151_{i}" for i in range(1,11)],
 "income":[f"c3251_{i}" for i in range(1,11)]}
ASC=[10,9,8,7,6,5,4,3,2,1]
MID=np.array([-14.,-10.,-6.,-3.,-1.,1.,3.,6.,10.,14.]);ERPS_MAX=2.25
CORRECT={"b5020":"1","b5030":"3","b5040":"2","b5050":"2"}
DK={"b5020":"4","b5030":"4","b5040":"3","b5050":"5"}
SKIP={"-888","-999","-777","-666","-555"}
def clean_id(x):
 if pd.isna(x):return pd.NA
 s=str(x).strip()
 try:
  f=float(s)
  if np.isfinite(f) and f.is_integer():return str(int(f))
 except (ValueError,TypeError):pass
 return s
def probability_features(row,cols):
 p=np.asarray(row,dtype=float)
 if not np.all(np.isfinite(p)) or np.any(p<0) or np.any(p>100) or not np.isclose(p.sum(),100,atol=1e-8,rtol=0):
  return None,None
 q=p/100
 mam=float(np.dot(q,MID))
 cdf=np.cumsum(q)[:-1]
 erps=float(np.sum(cdf*(1-cdf))/ERPS_MAX)
 return mam,erps
def main():
 bg=pd.read_csv(BG,usecols=[ID]+BGV,dtype=str,low_memory=False)
 mo_cols=[ID,COUNTRY,ROUND,WEIGHT]+[c for fam in FAMILIES.values() for c in fam]
 mo=pd.read_csv(MO,usecols=mo_cols,dtype=str,low_memory=False)
 bg[ID]=bg[ID].map(clean_id);mo[ID]=mo[ID].map(clean_id)
 mo[ROUND]=mo[ROUND].astype(str).str.strip();mo=mo.loc[mo[ROUND].eq(WAVE)].copy().reset_index(drop=True)
 bg=bg.drop_duplicates(ID)
 mo[WEIGHT]=pd.to_numeric(mo[WEIGHT],errors="coerce")
 for v in BGV: bg[v]=bg[v].astype("string").str.strip()
 for fam,cols in FAMILIES.items():
  mat=mo[[FAMILIES[fam][i-1] for i in ASC]].apply(pd.to_numeric,errors="coerce").to_numpy(float)
  means=[];erps=[]
  for row in mat:
   a,b=probability_features(row,cols);means.append(a);erps.append(b)
  mo[f"{fam}_mam_mean"]=means;mo[f"{fam}_erps"]=erps
 merged=mo.merge(bg,on=ID,how="inner",validate="one_to_one",suffixes=("","_bg"))
 merged[COUNTRY]=merged[COUNTRY].astype("string").str.strip()
 # Construct objective knowledge and DK counts; skip/missing responses are not silently scored.
 for v in ["b5020","b5030","b5040","b5050"]:
  merged[v]=merged[v].astype("string").str.strip()
  merged.loc[merged[v].isin(SKIP),v]=pd.NA
  merged[f"{v}_correct"]=merged[v].eq(CORRECT[v]).astype(float)
  merged.loc[merged[v].isna(),f"{v}_correct"]=np.nan
  merged[f"{v}_dk"]=merged[v].eq(DK[v]).astype(float)
  merged.loc[merged[v].isna(),f"{v}_dk"]=np.nan
 merged["knowledge_correct"]=merged[[f"{v}_correct" for v in CORRECT]].sum(axis=1,min_count=4)
 merged["knowledge_dk"]=merged[[f"{v}_dk" for v in DK]].sum(axis=1,min_count=4)
 # Keep categories nominal in the regression rather than impose linear spacing.
 cat_vars=["b4010","b4020","b4050","b4100","b4150","b5010"]
 for v in cat_vars:merged[v]=merged[v].astype("string").str.strip().replace(list(SKIP),pd.NA)
 merged["knowledge_correct"]=merged["knowledge_correct"].astype("Int64").astype("string")
 merged["knowledge_dk"]=merged["knowledge_dk"].astype("Int64").astype("string")
 outcomes=[f"{fam}_{metric}" for fam in FAMILIES for metric in ["mam_mean","erps"]]
 predictors=["C(b4010)","C(b4020)","C(b4050)","C(b4100)","C(b4150)","C(b5010)","C(knowledge_correct)","C(knowledge_dk)","C(a0020)"]
 block_terms={
  "decision_control":["C(b4010)"],
  "planning_horizon":["C(b4020)"],
  "risk_attitudes":["C(b4050)"],
  "general_trust_and_inequality":["C(b4100)","C(b4150)"],
  "financial_knowledge":["C(b5010)","C(knowledge_correct)","C(knowledge_dk)"]
 }
 complete=merged[outcomes+cat_vars+["knowledge_correct","knowledge_dk",WEIGHT,COUNTRY]].notna().all(axis=1)&merged[WEIGHT].gt(0)
 d=merged.loc[complete].copy().reset_index(drop=True)
 if len(d)<1000:raise ValueError(f"Insufficient linked complete cases: {len(d)}")
 formula_rhs=" + ".join(predictors)
 models={}
 for y in outcomes:
  formula=f"{y} ~ {formula_rhs}"
  fit=smf.wls(formula,data=d,weights=d[WEIGHT].astype(float)).fit(cov_type="HC3")
  reduced={}
  for block,terms in block_terms.items():
   rhs=" + ".join([t for t in predictors if t not in terms])
   fr=smf.wls(f"{y} ~ {rhs}",data=d,weights=d[WEIGHT].astype(float)).fit()
   partial=(fit.rsquared-fr.rsquared)/(1-fr.rsquared) if fr.rsquared<1 else None
   reduced[block]={"reduced_r2":round(float(fr.rsquared),6),"partial_r2":round(float(partial),6) if partial is not None else None}
  ci=fit.conf_int()
  coef={}
  for term in fit.params.index:
   if term=="Intercept":continue
   coef[term]={"estimate":round(float(fit.params[term]),6),"robust_se_hc3":round(float(fit.bse[term]),6),
    "p_value":float(fit.pvalues[term]),"ci95":[round(float(ci.loc[term,0]),6),round(float(ci.loc[term,1]),6)]}
  models[y]={"n":int(fit.nobs),"weighted_r2":round(float(fit.rsquared),6),
   "adjusted_r2":round(float(fit.rsquared_adj),6),"partial_r2_by_block":reduced,
   "coefficients":coef}
 # Country-stratified 70/30 holdout to check whether the association signal generalizes.
 rng=np.random.default_rng(20261210)
 train_mask=np.zeros(len(d),dtype=bool)
 for code in sorted(d[COUNTRY].unique()):
  ix=np.flatnonzero(d[COUNTRY].eq(code).to_numpy())
  rng.shuffle(ix)
  train_mask[ix[:int(round(.70*len(ix)))]]=True
 train=d.loc[train_mask].copy();test=d.loc[~train_mask].copy()
 holdout={}
 for y in outcomes:
  ftrain=smf.wls(f"{y} ~ {formula_rhs}",data=train,weights=train[WEIGHT].astype(float)).fit()
  pred=np.asarray(ftrain.predict(test),dtype=float)
  actual=test[y].to_numpy(float);wt=test[WEIGHT].to_numpy(float)
  mean=float(np.average(actual,weights=wt))
  sse=float(np.sum(wt*(actual-pred)**2));sst=float(np.sum(wt*(actual-mean)**2))
  holdout[y]={"train_n":int(len(train)),"test_n":int(len(test)),
   "train_weighted_r2":round(float(ftrain.rsquared),6),
   "test_weighted_r2":round(float(1-sse/sst),6) if sst>0 else None,
   "test_weighted_mae":round(float(np.average(np.abs(actual-pred),weights=wt)),6)}
 report={"status":"background_monthly_wave81_cross_block_associations","wave":81,
  "background_rows":int(len(bg)),"monthly_wave_rows":int(len(mo)),"linked_rows":int(len(merged)),
  "complete_model_n":int(len(d)),"holdout_split":{"seed":20261210,"train_share":0.70,"train_n":int(len(train)),"test_n":int(len(test)),"metrics":holdout},"countries":sorted([str(x) for x in d[COUNTRY].unique()]),
  "outcomes":outcomes,"predictor_blocks":block_terms,"models":models,
  "method_notes":[
   "Weighted least squares uses the CES monthly blended weight and country fixed effects.",
   "HC3 heteroskedasticity-robust standard errors are reported; they are not a full design-based variance estimator.",
   "All Background predictors are treated as categorical, including 0-10 trust, to avoid imposing linear category spacing.",
   "Objective knowledge correct-count and DK-count are separate descriptive variables; the four-item score is not treated as a validated scale.",
   "MAM expected changes use fixed-width-four outer-bin midpoints and are approximate; ERPS uncertainty is ordinal and nonparametric.",
   "Results are conditional associations, not causal effects. The merged sample is selected on complete observed predictors and valid probability vectors."
  ]}
 out=ROOT/"outputs"/"psychobusiness_background_monthly_wave81_associations.json";out.parent.mkdir(exist_ok=True)
 out.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
 print(json.dumps({"status":report["status"],"linked_rows":len(merged),"complete_model_n":len(d),"countries":len(report["countries"]),"outcomes":len(models),"output":str(out.relative_to(ROOT))}))
if __name__=="__main__":main()
