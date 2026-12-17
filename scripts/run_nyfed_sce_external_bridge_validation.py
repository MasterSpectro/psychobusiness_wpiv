#!/usr/bin/env python3
"""External partial replication: SCE numeracy/financial literacy vs inflation-density uncertainty."""
from __future__ import annotations
import hashlib,json,os,tempfile,urllib.request
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import rankdata
import statsmodels.api as sm

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"outputs"/"nyfed_sce_external_bridge_validation.json"
URLS={
 "latest":"https://www.newyorkfed.org/medialibrary/interactives/sce/sce/downloads/data/frbny-sce-public-microdata-latest.xlsx",
 "archive_2020_2024":"https://www.newyorkfed.org/medialibrary/interactives/sce/sce/downloads/data/frbny-sce-public-microdata-20-24.xlsx"
}
NUM_ITEMS={"QNUM1":150,"QNUM2":242,"QNUM3":10,"QNUM5":100,"QNUM6":5}
FIN_ITEMS={"QNUM8":3,"QNUM9":2}
SPECIAL={-999,-888,-777,-666,-555,-9999,-8888,-7777,-6666,-5555,9999,99999,999999}

def download(url):
 req=urllib.request.Request(url,headers={"User-Agent":"Psychobusiness-reproducible-research/1.0"})
 with urllib.request.urlopen(req,timeout=240) as response: raw=response.read()
 return raw,hashlib.sha256(raw).hexdigest()

def wmean(x,w):
 x=np.asarray(x,float);w=np.asarray(w,float);ok=np.isfinite(x)&np.isfinite(w)&(w>0)
 return float(np.average(x[ok],weights=w[ok])) if ok.sum() else None

def wcorr(x,y,w):
 x=np.asarray(x,float);y=np.asarray(y,float);w=np.asarray(w,float)
 ok=np.isfinite(x)&np.isfinite(y)&np.isfinite(w)&(w>0)
 if ok.sum()<30:return None
 rx=rankdata(x[ok],method="average");ry=rankdata(y[ok],method="average");ww=w[ok]
 mx=np.average(rx,weights=ww);my=np.average(ry,weights=ww)
 vx=np.average((rx-mx)**2,weights=ww);vy=np.average((ry-my)**2,weights=ww)
 if vx<=0 or vy<=0:return None
 return float(np.average((rx-mx)*(ry-my),weights=ww)/np.sqrt(vx*vy))

def summarize_dataset(name,url):
 raw,digest=download(url)
 with tempfile.NamedTemporaryFile(suffix=".xlsx") as tmp:
  tmp.write(raw);tmp.flush()
  # Header row is the second row; first row is the FRBNY data-use notice.
  df=pd.read_excel(tmp.name,sheet_name="Data",header=1,engine="openpyxl")
 needed=["date","userid","tenure","weight","Q9_iqr","Q9_var","Q9_mean","Q9_cent50",
         "_AGE_CAT","_EDU_CAT","_HH_INC_CAT","_REGION_CAT"]+list(NUM_ITEMS)+list(FIN_ITEMS)
 missing=[c for c in needed if c not in df.columns]
 if missing:raise ValueError(f"{name}: missing required columns {missing}")
 for c in list(NUM_ITEMS)+list(FIN_ITEMS)+["Q9_iqr","Q9_var","Q9_mean","Q9_cent50","weight"]:
  df[c]=pd.to_numeric(df[c],errors="coerce")
  df.loc[df[c].isin(SPECIAL),c]=np.nan
 df["userid"]=df["userid"].astype(str)
 df["date"]=df["date"].astype(str)
 df=df.sort_values(["userid","date"])
 # QNUM items are administered to new respondents only; retain one first complete entry per person.
 complete_q=df[list(NUM_ITEMS)+list(FIN_ITEMS)].notna().all(axis=1)
 entry=df.loc[complete_q].drop_duplicates("userid",keep="first").copy()
 if entry.empty:raise ValueError(f"{name}: no respondents with all seven QNUM items")
 for item,correct in {**NUM_ITEMS,**FIN_ITEMS}.items():
  entry[item+"_correct"]=(np.isclose(entry[item],correct)).astype(int)
 entry["numeracy_score"]=entry[[x+"_correct" for x in NUM_ITEMS]].sum(axis=1)
 entry["financial_literacy_score"]=entry[[x+"_correct" for x in FIN_ITEMS]].sum(axis=1)
 entry["knowledge_score_7"]=entry[[x+"_correct" for x in list(NUM_ITEMS)+list(FIN_ITEMS)]].sum(axis=1)
 entry=entry.loc[entry["Q9_iqr"].notna()&entry["weight"].gt(0)].copy()
 if len(entry)<100:raise ValueError(f"{name}: too few linked new respondents with Q9_iqr: {len(entry)}")
 w=entry["weight"].to_numpy(float);y=entry["Q9_iqr"].to_numpy(float)
 corr={}
 for score in ["numeracy_score","financial_literacy_score","knowledge_score_7"]:
  x=entry[score].to_numpy(float)
  corr[score]={"weighted_mean_score":wmean(x,w),
               "weighted_spearman_with_inflation_density_iqr":wcorr(x,y,w)}
 # Respondent bootstrap within this one-time entrant sample; deterministic.
 # The score-mean interval is an ordinary respondent bootstrap of the weighted
 # ratio estimator. It is explicitly not a design-based SCE variance estimate.
 rng=np.random.default_rng(20261210);boot={};score_mean_bootstrap={}
 for score in ["numeracy_score","financial_literacy_score","knowledge_score_7"]:
  x=entry[score].to_numpy(float);vals=[];mean_vals=[]
  for b in range(999):
   ix=rng.integers(0,len(entry),len(entry))
   z=wcorr(x[ix],y[ix],w[ix])
   if z is not None:vals.append(z)
   mean_vals.append(wmean(x[ix],w[ix]))
  score_mean_bootstrap[score]={
   "estimand":"weighted mean score among first complete QNUM responses linked to Q9_iqr",
   "point_estimate":wmean(x,w),
   "successful_replicates":len(mean_vals),
   "bootstrap_standard_error":float(np.std(mean_vals,ddof=1)),
   "weighted_mean_95_percentile_interval":[float(np.quantile(mean_vals,.025)),float(np.quantile(mean_vals,.975))],
   "method":"999 nonparametric respondent resamples with replacement; WGT is retained within each resample",
   "design_warning":"Approximate respondent-bootstrap interval only; not design-based and does not account for SCE panel recruitment, calibration, stratification or replicate-weight variance."
  }
  boot[score]={"successful_replicates":len(vals),
               "weighted_spearman_95_percentile_interval":[float(np.quantile(vals,.025)),float(np.quantile(vals,.975))] if vals else None}
 # Weighted linear sensitivity with categorical age/education/income/region controls.
 regressions={}
 for score in ["numeracy_score","financial_literacy_score","knowledge_score_7"]:
  cols=[score,"Q9_cent50","_AGE_CAT","_EDU_CAT","_HH_INC_CAT","_REGION_CAT"]
  d=entry[["Q9_iqr","weight"]+cols].dropna().copy()
  X=pd.get_dummies(d[cols].astype({score:float,"Q9_cent50":float}),columns=cols[2:],drop_first=True,dtype=float)
  X=sm.add_constant(X,has_constant="add")
  fit=sm.WLS(d["Q9_iqr"].astype(float),X,weights=d["weight"].astype(float)).fit(cov_type="HC3")
  regressions[score]={"n":int(len(d)),"coefficient":float(fit.params[score]),
                     "robust_se_HC3":float(fit.bse[score]),"pvalue":float(fit.pvalues[score]),
                     "ci95":[float(fit.conf_int().loc[score,0]),float(fit.conf_int().loc[score,1])],
                     "r_squared":float(fit.rsquared),"control_Q9_cent50":True}
 variance_models={}
 for score in ["numeracy_score","financial_literacy_score","knowledge_score_7"]:
  cols=[score,"Q9_cent50","_AGE_CAT","_EDU_CAT","_HH_INC_CAT","_REGION_CAT"]
  d=entry[["Q9_var","weight"]+cols].dropna().copy()
  d=d.loc[d["Q9_var"].ge(0)&d["weight"].gt(0)].copy()
  X=pd.get_dummies(d[cols].astype({score:float,"Q9_cent50":float}),columns=cols[2:],drop_first=True,dtype=float)
  X=sm.add_constant(X,has_constant="add")
  fit=sm.WLS(np.log1p(d["Q9_var"].astype(float)),X,weights=d["weight"].astype(float)).fit(cov_type="HC3")
  variance_models[score]={"n":int(len(d)),"log_variance_coefficient":float(fit.params[score]),
    "robust_se_HC3":float(fit.bse[score]),"pvalue":float(fit.pvalues[score]),
    "ci95":[float(fit.conf_int().loc[score,0]),float(fit.conf_int().loc[score,1])],
    "r_squared":float(fit.rsquared),"control_Q9_cent50":True}
 item_rates={item:{"correct_rate_weighted":wmean(entry[item+"_correct"],w),
                   "n_nonmissing":int(entry[item+"_correct"].notna().sum())}
             for item in list(NUM_ITEMS)+list(FIN_ITEMS)}
 return {"source":name,"url":url,"bytes":len(raw),"sha256":digest,
         "rows_in_workbook":int(len(df)),"unique_new_respondents_complete_qnum":int(len(entry)),
         "date_min":str(entry["date"].min()),"date_max":str(entry["date"].max()),
         "weighted_mean_Q9_inflation_density_IQR":wmean(y,w),
         "item_correct_rates":item_rates,"weighted_correlations":corr,
         "bootstrap":boot,"weighted_score_mean_bootstrap":score_mean_bootstrap,
         "weighted_regressions_HC3":regressions,"log_variance_sensitivity_HC3":variance_models,
         "scoring":{"numeracy_items":NUM_ITEMS,"financial_literacy_items":FIN_ITEMS,
                    "total_score":"Exploratory only; no unidimensional scale claim.",
                    "correct_coding":"QNUM8=3 (less purchasing power); QNUM9=2 (false)."},
         "limits":[
          "QNUM items are asked only of new respondents; analysis retains one first complete QNUM record per userid.",
          "Q9_iqr is the SCE one-year-ahead inflation density interquartile range, a conceptual analogue of dispersion, not the CES ERPS formula.",
          "The SCE is a U.S. national panel; this is external module-level replication, not cross-country invariance.",
          "No exact CES Background–Monthly CCA replication is claimed.",
          "Weighted regressions use SCE weight with HC3 robust standard errors and control for median inflation forecast Q9_cent50; this does not fully reproduce the SCE complex sample design.",
          "Bootstrap intervals for weighted score means are respondent-level nonparametric intervals and are not design-based SCE variance estimates.",
          "No respondent IDs or row-level records are exported."
         ]}

def main():
 results=[]
 for name,url in URLS.items():
  try:results.append(summarize_dataset(name,url))
  except Exception as exc:results.append({"source":name,"url":url,"error":repr(exc)})
 OUT.parent.mkdir(exist_ok=True)
 OUT.write_text(json.dumps({"status":"nyfed_sce_external_partial_bridge_validation","method_version":"1.2",
  "bootstrap_protocol":{"replicates":999,"seed":20261210,"unit":"respondent",
   "resampling":"nonparametric respondent resampling with replacement; original survey weights retained within each resample",
   "interval":"percentile 95%","design_based":False,
   "warning":"These bootstrap intervals are approximate respondent-level intervals, not design-based SCE variance estimates."},
  "downloaded_at_utc":pd.Timestamp.now(tz="UTC").isoformat(),"results":results,
  "attribution":"Source: Survey of Consumer Expectations, © 2013-2026 Federal Reserve Bank of New York (FRBNY). The SCE data are available without charge at newyorkfed.org and may be used subject to license terms posted there. FRBNY disclaims any responsibility for this analysis and interpretation of SCE data."},indent=2),encoding="utf-8")
 print(json.dumps({"status":"nyfed_sce_external_partial_bridge_validation",
   "datasets":[{"source":x["source"],"n":x.get("unique_new_respondents_complete_qnum"),"error":x.get("error")} for x in results]}))
if __name__=="__main__":main()
