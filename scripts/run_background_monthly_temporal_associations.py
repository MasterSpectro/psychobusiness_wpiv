#!/usr/bin/env python3
"""Temporal replication of Background-to-Monthly cross-block models on waves 73, 76, 81."""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
ROOT=Path(__file__).resolve().parents[1]
BG=ROOT/"data"/"raw"/"ecb.CES_data_background.en.csv"
MO=ROOT/"data"/"raw"/"ecb.CES_data_2026_monthly.en.csv"
WAVES=["73","76","81"];ID="a0010";COUNTRY="a0020";ROUND="a0030";WEIGHT="wgt"
BGV=["b4010","b4020","b4050","b4100","b4150","b5010","b5020","b5030","b5040","b5050"]
FAMILIES={"price":[f"c1152_{i}" for i in range(1,11)],"home_price":[f"c2151_{i}" for i in range(1,11)],"income":[f"c3251_{i}" for i in range(1,11)]}
ASC=[10,9,8,7,6,5,4,3,2,1];MID=np.array([-14.,-10.,-6.,-3.,-1.,1.,3.,6.,10.,14.]);ERPS_MAX=2.25
CORRECT={"b5020":"1","b5030":"3","b5040":"2","b5050":"2"};DK={"b5020":"4","b5030":"4","b5040":"3","b5050":"5"}
SKIP={"-888","-999","-777","-666","-555"}
PRED=["C(b4010)","C(b4020)","C(b4050)","C(b4100)","C(b4150)","C(b5010)","C(knowledge_correct)","C(knowledge_dk)","C(a0020)"]
BLOCKS={"decision_control":["C(b4010)"],"planning_horizon":["C(b4020)"],"risk_attitudes":["C(b4050)"],"general_trust_and_inequality":["C(b4100)","C(b4150)"],"financial_knowledge":["C(b5010)","C(knowledge_correct)","C(knowledge_dk)"]}
OUTCOMES=[f"{fam}_{m}" for fam in FAMILIES for m in ["mam_mean","erps"]]
def clean_id(x):
 if pd.isna(x):return pd.NA
 s=str(x).strip()
 try:
  f=float(s)
  if np.isfinite(f) and f.is_integer():return str(int(f))
 except (ValueError,TypeError):pass
 return s
def derive_probability(row):
 p=np.asarray(row,float)
 if not np.all(np.isfinite(p)) or np.any(p<0) or np.any(p>100) or not np.isclose(p.sum(),100,atol=1e-8,rtol=0):return np.nan,np.nan
 q=p/100;mam=float(q@MID);cdf=np.cumsum(q)[:-1];erps=float(np.sum(cdf*(1-cdf))/ERPS_MAX)
 return mam,erps
def main():
 bg=pd.read_csv(BG,usecols=[ID]+BGV,dtype=str,low_memory=False);bg[ID]=bg[ID].map(clean_id);bg=bg.drop_duplicates(ID)
 for v in BGV:bg[v]=bg[v].astype("string").str.strip()
 mo_cols=[ID,COUNTRY,ROUND,WEIGHT]+[c for fam in FAMILIES.values() for c in fam]
 mo=pd.read_csv(MO,usecols=mo_cols,dtype=str,low_memory=False);mo[ID]=mo[ID].map(clean_id);mo[ROUND]=mo[ROUND].astype(str).str.strip()
 mo[WEIGHT]=pd.to_numeric(mo[WEIGHT],errors="coerce")
 waves=[]
 for wave in WAVES:
  m=mo.loc[mo[ROUND].eq(wave)].copy().reset_index(drop=True)
  m[COUNTRY]=m[COUNTRY].astype("string").str.strip()
  for fam in FAMILIES:
   mat=m[[FAMILIES[fam][i-1] for i in ASC]].apply(pd.to_numeric,errors="coerce").to_numpy(float)
   vals=[derive_probability(row) for row in mat]
   m[f"{fam}_mam_mean"]=[v[0] for v in vals];m[f"{fam}_erps"]=[v[1] for v in vals]
  d=m.merge(bg,on=ID,how="inner",validate="one_to_one")
  for v in ["b5020","b5030","b5040","b5050"]:
   d[v]=d[v].astype("string").str.strip().replace(list(SKIP),pd.NA)
   d[f"{v}_correct"]=d[v].eq(CORRECT[v]).astype(float);d.loc[d[v].isna(),f"{v}_correct"]=np.nan
   d[f"{v}_dk"]=d[v].eq(DK[v]).astype(float);d.loc[d[v].isna(),f"{v}_dk"]=np.nan
  d["knowledge_correct"]=d[[f"{v}_correct" for v in CORRECT]].sum(axis=1,min_count=4)
  d["knowledge_dk"]=d[[f"{v}_dk" for v in DK]].sum(axis=1,min_count=4)
  cat=["b4010","b4020","b4050","b4100","b4150","b5010"]
  for v in cat:d[v]=d[v].astype("string").str.strip().replace(list(SKIP),pd.NA)
  d["knowledge_correct"]=d["knowledge_correct"].astype("Int64").astype("string")
  d["knowledge_dk"]=d["knowledge_dk"].astype("Int64").astype("string")
  complete=d[OUTCOMES+cat+["knowledge_correct","knowledge_dk",WEIGHT,COUNTRY]].notna().all(axis=1)&d[WEIGHT].gt(0)
  x=d.loc[complete].copy()
  if len(x)<1000:raise ValueError(f"Wave {wave}: only {len(x)} complete linked cases")
  formula_rhs=" + ".join(PRED);models={}
  for y in OUTCOMES:
   fit=smf.wls(f"{y} ~ {formula_rhs}",data=x,weights=x[WEIGHT].astype(float)).fit(cov_type="HC3")
   partial={}
   for block,terms in BLOCKS.items():
    rhs=" + ".join(t for t in PRED if t not in terms)
    reduced=smf.wls(f"{y} ~ {rhs}",data=x,weights=x[WEIGHT].astype(float)).fit()
    partial[block]=round(float((fit.rsquared-reduced.rsquared)/(1-reduced.rsquared)),6)
   ci=fit.conf_int();coef={}
   for term in ["C(b4100)[T.10]","C(b4100)[T.8]","C(b4150)[T.7]","C(knowledge_correct)[T.3]","C(knowledge_correct)[T.4]"]:
    if term in fit.params.index:
     coef[term]={"estimate":round(float(fit.params[term]),6),"p_value":float(fit.pvalues[term]),
       "ci95":[round(float(ci.loc[term,0]),6),round(float(ci.loc[term,1]),6)]}
   models[y]={"weighted_r2":round(float(fit.rsquared),6),"partial_r2_by_block":partial,"selected_coefficients":coef}
  waves.append({"wave":wave,"monthly_n":int(len(m)),"linked_n":int(len(d)),"complete_n":int(len(x)),
   "countries":sorted([str(v) for v in x[COUNTRY].unique()]),"models":models})
 report={"status":"background_monthly_cross_block_temporal_replication","waves":waves,
  "guardrails":[
   "Waves 73, 76 and 81 have the same three 10-bin probability families available in the 2026 Monthly release.",
   "Respondents may recur across waves; this is temporal replication, not an independent external validation sample.",
   "MAM means use approximate bin midpoints; ERPS uncertainty is ordinal and nonparametric.",
   "Weighted least squares includes country fixed effects and HC3 robust standard errors; HC3 is not a complete survey-design variance estimator.",
   "Models are associational, not causal; no Psychobusiness index is produced."
  ]}
 out=ROOT/"outputs"/"psychobusiness_background_monthly_temporal_associations.json";out.parent.mkdir(exist_ok=True)
 out.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
 print(json.dumps({"status":report["status"],"waves":{x["wave"]:x["complete_n"] for x in waves},"output":str(out.relative_to(ROOT))}))
if __name__=="__main__":main()
