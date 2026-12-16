#!/usr/bin/env python3
"""Aggregate descriptives for the exact French WPIV M3 complete-case sample."""
from __future__ import annotations
import argparse,json,sys
from pathlib import Path
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from scripts.run_wpiv import load_data,construct_features,add_group_stats,make_panel,yml

NEEDED=["c6120_next","c6120","c1120","u_it","mu_loo","d_loo",
        "c3010","c3110","income_q","age_2","age_3","age_4","wgt"]
LABELS={
 "c6120_next":"Expectation for household spending over the next 12 months, next-wave outcome",
 "c6120":"Expectation for household spending over the next 12 months, current-wave lagged outcome control",
 "c1120":"Point expectation of price change",
 "u_it":"Normalized Shannon entropy of six-bin inflation distribution",
 "mu_loo":"Leave-one-out income-quintile × wave mean of C1120",
 "d_loo":"Leave-one-out income-quintile × wave weighted SD of C1120",
 "c3010":"Own household financial situation over the past 12 months",
 "c3110":"Expected own household financial situation over the next 12 months",
}
def wquant(x,w,q):
 x=np.asarray(x,float);w=np.asarray(w,float);ok=np.isfinite(x)&np.isfinite(w)&(w>0)
 x,w=x[ok],w[ok]
 if not len(x): return None
 o=np.argsort(x);x,w=x[o],w[o];cent=np.cumsum(w)-.5*w
 return float(np.interp(q*w.sum(),cent,x,left=x[0],right=x[-1]))
def stats(x,w):
 x=np.asarray(x,float);w=np.asarray(w,float);ok=np.isfinite(x)&np.isfinite(w)&(w>0);x,w=x[ok],w[ok]
 if not len(x): return {"n":0}
 m=float(np.average(x,weights=w));sd=float(np.sqrt(np.average((x-m)**2,weights=w)))
 return {"n":int(len(x)),"mean_unweighted":float(x.mean()),"sd_unweighted":float(x.std(ddof=1)),
  "median_unweighted":float(np.median(x)),"q25_unweighted":float(np.quantile(x,.25)),
  "q75_unweighted":float(np.quantile(x,.75)),"min":float(x.min()),"max":float(x.max()),
  "mean_WGT":m,"sd_WGT":sd,"median_WGT":wquant(x,w,.5),
  "q25_WGT":wquant(x,w,.25),"q75_WGT":wquant(x,w,.75)}
def main():
 ap=argparse.ArgumentParser();ap.add_argument("--config",default="config/study.yml")
 ap.add_argument("--out",default="outputs/wpiv_m3_descriptives.json");args=ap.parse_args()
 cfg=yml((ROOT/args.config).resolve());raw=(ROOT/cfg.get("raw_dir","data/raw")).resolve()
 data,_=load_data(raw);d=construct_features(data);d,_=add_group_stats(d);panel=make_panel(d)
 x=panel.dropna(subset=NEEDED).copy();x=x.loc[x.wgt>0].copy()
 if x.empty: raise RuntimeError("No complete-case French M3 sample.")
 variables={v:{"label":LABELS[v],**stats(x[v],x.wgt)} for v in LABELS}
 categories={}
 for v,label in [("income_q","Household income quintile"),("age_group","Age category")]:
  rows=[]
  for cat,n in x[v].value_counts(dropna=False).sort_index().items():
   mask=x[v].eq(cat);rows.append({"category":int(cat),"n":int(n),
    "share_pct_unweighted":float(100*n/len(x)),
    "share_pct_WGT":float(100*x.loc[mask,"wgt"].sum()/x.wgt.sum())})
  categories[v]={"label":label,"categories":rows}
 by_wave=x.groupby("wave").agg(n=("a0010","size"),respondents=("a0010","nunique"),
  mean_U=("u_it","mean"),mean_D=("d_loo","mean"),mean_C1120=("c1120","mean")).reset_index()
 counts=x.groupby("a0010").size()
 report={"status":"wpiv_french_m3_descriptive_audit",
  "sample":{"nobs":int(len(x)),"respondents":int(x.a0010.nunique()),
   "waves":sorted(map(int,x.wave.unique())),"n_waves":int(x.wave.nunique()),
   "mean_waves_per_respondent":float(counts.mean()),
   "median_waves_per_respondent":float(counts.median()),
   "min_waves_per_respondent":int(counts.min()),
   "max_waves_per_respondent":int(counts.max()),
   "total_WGT":float(x.wgt.sum()),
   "effective_n_rule":"same M3 complete-case sample; n_eff >= 100 for leave-one-out group statistics"},
  "continuous_variables":variables,"categorical_controls":categories,
  "wave_support":by_wave.to_dict(orient="records"),
  "limitations":["Descriptives are conditional on the exact M3 complete-case sample.",
   "Weighted summaries use WGT and are not design-based standard errors.",
   "No respondent identifiers or row-level observations are exported."]}
 out=(ROOT/args.out).resolve();out.parent.mkdir(parents=True,exist_ok=True)
 out.write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding="utf-8")
 print(json.dumps({"status":report["status"],"nobs":len(x),"respondents":int(x.a0010.nunique()),
  "waves":int(x.wave.nunique()),"output":str(out.relative_to(ROOT))},indent=2))
if __name__=="__main__":main()


# Reproducibility note: this analysis is exploratory unless its protocol and
# external validation criteria have been independently registered and reviewed.
