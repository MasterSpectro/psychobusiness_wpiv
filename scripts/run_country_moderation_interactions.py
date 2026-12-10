#!/usr/bin/env python3
"""Country moderation models for key Background-to-Monthly wave-81 associations."""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
ROOT=Path(__file__).resolve().parents[1]
BG=ROOT/"data"/"raw"/"ecb.CES_data_background.en.csv"
MO=ROOT/"data"/"raw"/"ecb.CES_data_2026_monthly.en.csv"
ID="a0010";COUNTRY="a0020";ROUND="a0030";WEIGHT="wgt";WAVE="81"
BGV=["b4010","b4020","b4050","b4100","b4150","b5010","b5020","b5030","b5040","b5050"]
FAMS={"price":[f"c1152_{i}" for i in range(1,11)],"home_price":[f"c2151_{i}" for i in range(1,11)],"income":[f"c3251_{i}" for i in range(1,11)]}
ASC=[10,9,8,7,6,5,4,3,2,1];MID=np.array([-14.,-10.,-6.,-3.,-1.,1.,3.,6.,10.,14.]);ERPS_MAX=2.25
CORRECT={"b5020":"1","b5030":"3","b5040":"2","b5050":"2"};DK={"b5020":"4","b5030":"4","b5040":"3","b5050":"5"}
SKIP={"-888","-999","-777","-666","-555"}
def clean_id(x):
 if pd.isna(x):return pd.NA
 s=str(x).strip()
 try:
  f=float(s)
  if np.isfinite(f) and f.is_integer():return str(int(f))
 except (ValueError,TypeError):pass
 return s
def weighted_midrank(v,w):
 s=pd.Series(v).astype("string");w=np.asarray(w,float);counts={}
 for k in s.dropna().unique():counts[str(k)]=float(w[s.eq(k).to_numpy()].sum())
 total=sum(counts.values());cum=0.;mapping={}
 for k in sorted(counts,key=lambda x:float(x) if x.replace(".","",1).isdigit() else x):
  cw=counts[k];mapping[k]=(cum+cw/2)/total;cum+=cw
 return s.map(mapping).astype(float).to_numpy()
def derive(p):
 p=np.asarray(p,float)
 if not np.all(np.isfinite(p)) or np.any(p<0) or np.any(p>100) or not np.isclose(p.sum(),100,atol=1e-8,rtol=0):return np.nan,np.nan
 q=p/100;mam=float(q@MID);cdf=np.cumsum(q)[:-1];return mam,float(np.sum(cdf*(1-cdf))/ERPS_MAX)
def fit_interaction(d,y,predictor,formula_base,formula_interaction,interaction_pattern):
 w=d[WEIGHT].to_numpy(float)
 base=smf.wls(formula_base,data=d,weights=w).fit()
 inter=smf.wls(formula_interaction,data=d,weights=w).fit(cov_type="HC3")
 partial=(inter.rsquared-base.rsquared)/(1-base.rsquared) if base.rsquared<1 else None
 names=list(inter.params.index);patterns=interaction_pattern if isinstance(interaction_pattern,(list,tuple)) else [interaction_pattern]\n idx=[i for i,n in enumerate(names) if "C(a0020)[T." in n and any(p in n for p in patterns)]
 test=None
 if idx:
  R=np.zeros((len(idx),len(names)))
  for r,i in enumerate(idx):R[r,i]=1
  wt=inter.wald_test(R,scalar=True)
  test={"statistic":float(np.asarray(wt.statistic).squeeze()),"p_value":float(np.asarray(wt.pvalue).squeeze()),"df":len(idx)}
 slopes={}
 for country in sorted(d[COUNTRY].unique()):
  L=np.zeros(len(names));L[names.index(predictor)]=1
  for i,n in enumerate(names):
   if predictor in n and f"[T.{country}]" in n:L[i]=1
  tr=inter.t_test(L)
  ci=np.asarray(tr.conf_int()).reshape(-1)
  slopes[str(country)]={"estimate":round(float(np.asarray(tr.effect).squeeze()),6),
   "robust_se_hc3":round(float(np.asarray(tr.sd).squeeze()),6),
   "p_value":float(np.asarray(tr.pvalue).squeeze()),
   "ci95":[round(float(ci[0]),6),round(float(ci[1]),6)]}
 return {"n":len(d),"base_r2":round(float(base.rsquared),6),"interaction_r2":round(float(inter.rsquared),6),
  "interaction_partial_r2":round(float(partial),6) if partial is not None else None,
  "interaction_hc3_wald":test,"country_slopes":slopes}
def main():
 bg=pd.read_csv(BG,usecols=[ID]+BGV,dtype=str,low_memory=False);bg[ID]=bg[ID].map(clean_id);bg=bg.drop_duplicates(ID)
 mo_cols=[ID,COUNTRY,ROUND,WEIGHT]+[c for a in FAMS.values() for c in a]
 mo=pd.read_csv(MO,usecols=mo_cols,dtype=str,low_memory=False);mo[ID]=mo[ID].map(clean_id)
 mo[ROUND]=mo[ROUND].astype(str).str.strip();mo=mo.loc[mo[ROUND].eq(WAVE)].copy().reset_index(drop=True)
 mo[WEIGHT]=pd.to_numeric(mo[WEIGHT],errors="coerce");mo[COUNTRY]=mo[COUNTRY].astype("string").str.strip()
 for fam in FAMS:
  mat=mo[[FAMS[fam][i-1] for i in ASC]].apply(pd.to_numeric,errors="coerce").to_numpy(float)
  vals=[derive(row) for row in mat];mo[f"{fam}_mam_mean"]=[x[0] for x in vals];mo[f"{fam}_erps"]=[x[1] for x in vals]
 d=mo.merge(bg,on=ID,how="inner",validate="one_to_one")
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
 outcomes=["price_mam_mean","price_erps","home_price_erps","income_erps"]
 complete=d[outcomes+cat+["knowledge_correct","knowledge_dk",WEIGHT,COUNTRY]].notna().all(axis=1)&d[WEIGHT].gt(0)
 d=d.loc[complete].copy().reset_index(drop=True)
 # Country-specific weighted midranks make the ordinal slopes comparable within each national sample.
 for raw,pred in [("b4100","trust_rank"),("b4150","inequality_rank"),("knowledge_correct","knowledge_rank")]:
  d[pred]=np.nan
  for country,g in d.groupby(COUNTRY):
   ix=g.index.to_numpy();d.loc[ix,pred]=weighted_midrank(g[raw],g[WEIGHT].to_numpy(float))
 controls="C(b4010)+C(b4020)+C(b4050)+C(b5010)+C(knowledge_dk)"
 price_base=f"price_mam_mean ~ C({COUNTRY}) + trust_rank + inequality_rank + knowledge_rank + {controls}"
 price_int=f"price_mam_mean ~ C({COUNTRY}) + trust_rank*C({COUNTRY}) + inequality_rank*C({COUNTRY}) + knowledge_rank + {controls}"
 price=fit_interaction(d,"price_mam_mean","trust_rank",price_base,price_int,["trust_rank","inequality_rank"])
 # Also report inequality slopes from the same fitted interaction model.
 def slopes_from_model(model_result,predictor):
  names=list(model_result.params.index);out={}
  for country in sorted(d[COUNTRY].unique()):
   L=np.zeros(len(names));L[names.index(predictor)]=1
   for i,n in enumerate(names):
    if predictor in n and f"[T.{country}]" in n:L[i]=1
   tr=model_result.t_test(L);ci=np.asarray(tr.conf_int()).reshape(-1)
   out[str(country)]={"estimate":round(float(np.asarray(tr.effect).squeeze()),6),
    "robust_se_hc3":round(float(np.asarray(tr.sd).squeeze()),6),
    "p_value":float(np.asarray(tr.pvalue).squeeze()),"ci95":[round(float(ci[0]),6),round(float(ci[1]),6)]}
  return out
 # Refit price interaction model to extract b4150 slopes.
 price_fit=smf.wls(price_int,data=d,weights=d[WEIGHT].to_numpy(float)).fit(cov_type="HC3")
 price["inequality_country_slopes"]=slopes_from_model(price_fit,"inequality_rank")
 erps={}
 for y in ["price_erps","home_price_erps","income_erps"]:
  base=f"{y} ~ C({COUNTRY}) + knowledge_rank + trust_rank + inequality_rank + {controls}"
  inter=f"{y} ~ C({COUNTRY}) + knowledge_rank*C({COUNTRY}) + trust_rank + inequality_rank + {controls}"
  erps[y]=fit_interaction(d,y,"knowledge_rank",base,inter,["knowledge_rank"])
 report={"status":"country_moderation_interaction_models","wave":81,"n":len(d),
  "countries":sorted([str(x) for x in d[COUNTRY].unique()]),
  "ordinal_predictor_scaling":"Within-country weighted midranks on [0,1]; interaction slopes describe the change across the within-country ordinal distribution.",
  "price_expectation_moderation":price,"uncertainty_moderation":erps,
  "guardrails":[
   "Interaction models test whether within-country ordinal slopes differ by country; they do not establish causal effects.",
   "HC3 robust Wald tests are not a full survey-design variance estimator.",
   "MAM price expected changes are approximate; ERPS is nonparametric ordinal uncertainty.",
   "The knowledge count is a descriptive four-item score with low KR-20; no validated knowledge scale is assumed."
  ]}
 out=ROOT/"outputs"/"psychobusiness_country_moderation_interactions.json";out.parent.mkdir(exist_ok=True)
 out.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
 print(json.dumps({"status":report["status"],"n":len(d),"countries":len(report["countries"]),"output":str(out.relative_to(ROOT))}))
if __name__=="__main__":main()
