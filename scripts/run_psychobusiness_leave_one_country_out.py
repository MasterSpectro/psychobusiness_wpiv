#!/usr/bin/env python3
"""Leave-one-country-out transport test for Background predictors of Monthly expectations."""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.api as sm
ROOT=Path(__file__).resolve().parents[1]
BG=ROOT/"data"/"raw"/"ecb.CES_data_background.en.csv"
MO=ROOT/"data"/"raw"/"ecb.CES_data_2026_monthly.en.csv"
ID="a0010";COUNTRY="a0020";ROUND="a0030";WEIGHT="wgt";WAVE="81"
BGV=["b4010","b4020","b4050","b4100","b4150","b5010","b5020","b5030","b5040","b5050"]
FAMS={"price":[f"c1152_{i}" for i in range(1,11)],
      "home_price":[f"c2151_{i}" for i in range(1,11)],
      "income":[f"c3251_{i}" for i in range(1,11)]}
ASC=list(range(10,0,-1));MID=np.array([-14.,-10.,-6.,-3.,-1.,1.,3.,6.,10.,14.]);ERPS_MAX=2.25
CORRECT={"b5020":"1","b5030":"3","b5040":"2","b5050":"2"}
DK={"b5020":"4","b5030":"4","b5040":"3","b5050":"5"}
SKIP={"-888","-999","-777","-666","-555"}
CATS=["b4010","b4020","b4050","b4100","b4150","b5010","knowledge_correct","knowledge_dk"]
OUTCOMES=[f"{f}_{m}" for f in FAMS for m in ("mam","erps")]

def clean_id(x):
    if pd.isna(x): return pd.NA
    s=str(x).strip()
    try:
        z=float(s)
        if np.isfinite(z) and z.is_integer(): return str(int(z))
    except (ValueError,TypeError): pass
    return s

def derive(row):
    p=np.asarray(row,float)
    if not np.all(np.isfinite(p)) or np.any(p<0) or np.any(p>100) or not np.isclose(p.sum(),100,atol=1e-8,rtol=0):
        return np.nan,np.nan
    q=p/100.;mam=float(q@MID);cdf=np.cumsum(q)[:-1]
    return mam,float(np.sum(cdf*(1-cdf))/ERPS_MAX)

def metrics(y,pred,w):
    y=np.asarray(y,float);pred=np.asarray(pred,float);w=np.asarray(w,float)
    mu=float(np.average(y,weights=w));sse=float(np.sum(w*(y-pred)**2));sst=float(np.sum(w*(y-mu)**2))
    return {"weighted_r2":float(1-sse/sst) if sst>0 else None,
            "weighted_mae":float(np.average(np.abs(y-pred),weights=w)),
            "weighted_rmse":float(np.sqrt(np.average((y-pred)**2,weights=w)))}

def main():
    bg=pd.read_csv(BG,usecols=[ID]+BGV,dtype=str,low_memory=False)
    bg[ID]=bg[ID].map(clean_id);bg=bg.drop_duplicates(ID,keep="first")
    for v in BGV:bg[v]=bg[v].astype("string").str.strip()
    cols=[ID,COUNTRY,ROUND,WEIGHT]+[c for xs in FAMS.values() for c in xs]
    mo=pd.read_csv(MO,usecols=cols,dtype=str,low_memory=False)
    mo[ID]=mo[ID].map(clean_id);mo[ROUND]=mo[ROUND].astype(str).str.strip()
    mo=mo.loc[mo[ROUND].eq(WAVE)].copy().reset_index(drop=True)
    mo[COUNTRY]=mo[COUNTRY].astype("string").str.strip();mo[WEIGHT]=pd.to_numeric(mo[WEIGHT],errors="coerce")
    for fam,items in FAMS.items():
        mat=mo[[items[i-1] for i in ASC]].apply(pd.to_numeric,errors="coerce").to_numpy(float)
        z=[derive(row) for row in mat]
        mo[f"{fam}_mam"]=[v[0] for v in z];mo[f"{fam}_erps"]=[v[1] for v in z]
    d=mo.merge(bg,on=ID,how="inner",validate="one_to_one")
    for v in ["b5020","b5030","b5040","b5050"]:
        d[v]=d[v].astype("string").str.strip().replace(list(SKIP),pd.NA)
        d[f"{v}_correct"]=d[v].eq(CORRECT[v]).astype(float);d.loc[d[v].isna(),f"{v}_correct"]=np.nan
        d[f"{v}_dk"]=d[v].eq(DK[v]).astype(float);d.loc[d[v].isna(),f"{v}_dk"]=np.nan
    d["knowledge_correct"]=d[[f"{v}_correct" for v in CORRECT]].sum(axis=1,min_count=4).astype("Int64").astype("string")
    d["knowledge_dk"]=d[[f"{v}_dk" for v in DK]].sum(axis=1,min_count=4).astype("Int64").astype("string")
    for v in ["b4010","b4020","b4050","b4100","b4150","b5010"]:
        d[v]=d[v].astype("string").str.strip().replace(list(SKIP),pd.NA)
    ok=d[OUTCOMES+CATS+[COUNTRY,WEIGHT]].notna().all(axis=1)&d[WEIGHT].gt(0)
    d=d.loc[ok].copy().reset_index(drop=True)
    countries=sorted(d[COUNTRY].astype(str).unique())
    if len(countries)!=11: raise ValueError(f"Expected 11 countries, found {len(countries)}")
    collected={y:{"actual":[],"baseline":[],"model":[],"weights":[]} for y in OUTCOMES}
    per_country={}
    for held in countries:
        tr=d.loc[d[COUNTRY].astype(str).ne(held)].copy()
        te=d.loc[d[COUNTRY].astype(str).eq(held)].copy()
        combined=pd.concat([tr[CATS],te[CATS]],ignore_index=True)
        X=pd.get_dummies(combined,columns=CATS,dtype=float,drop_first=True)
        xt=X.iloc[:len(tr)].copy();xv=X.iloc[len(tr):].copy()
        cols=[c for c in xt.columns if float(xt[c].sum())>0]
        xt=sm.add_constant(xt[cols],has_constant="add")
        xv=sm.add_constant(xv[cols],has_constant="add")
        per_country[held]={"train_n":len(tr),"test_n":len(te),"outcomes":{}}
        for y in OUTCOMES:
            wtr=tr[WEIGHT].astype(float).to_numpy();wte=te[WEIGHT].astype(float).to_numpy()
            base=float(np.average(tr[y].astype(float),weights=wtr))
            fit=sm.WLS(tr[y].astype(float).to_numpy(),xt.to_numpy(),weights=wtr).fit()
            pred=np.asarray(fit.predict(xv.to_numpy()),float)
            mb=metrics(te[y],np.repeat(base,len(te)),wte)
            mm=metrics(te[y],pred,wte)
            per_country[held]["outcomes"][y]={"training_weighted_mean_baseline":mb,"background_attributes_model":mm,
                "test_weighted_r2_gain_vs_training_mean":(mm["weighted_r2"]-mb["weighted_r2"]) if mm["weighted_r2"] is not None and mb["weighted_r2"] is not None else None}
            collected[y]["actual"].extend(te[y].astype(float).tolist())
            collected[y]["baseline"].extend(np.repeat(base,len(te)).tolist())
            collected[y]["model"].extend(pred.tolist())
            collected[y]["weights"].extend(wte.tolist())
    pooled={}
    for y,z in collected.items():
        pooled[y]={"training_weighted_mean_baseline":metrics(z["actual"],z["baseline"],z["weights"]),
                   "background_attributes_model":metrics(z["actual"],z["model"],z["weights"])}
        pooled[y]["pooled_weighted_r2_gain_vs_training_mean"]=pooled[y]["background_attributes_model"]["weighted_r2"]-pooled[y]["training_weighted_mean_baseline"]["weighted_r2"]
    report={"status":"leave_one_country_out_wave81","wave":81,"n_complete":int(len(d)),
      "baseline_definition":"Weighted mean outcome in the ten-country training sample; not a country-only baseline.",
      "predictors":"Background attributes only; the held-out country is excluded from predictors.",
      "countries":countries,"country_results":per_country,"pooled_out_of_country_results":pooled,
      "guardrails":[
       "Each country is entirely excluded from model training and predicted from the other ten countries.",
       "The baseline is the weighted mean of the ten-country training sample; the model adds Background categorical predictors without country indicators.",
       "This tests transport across countries within the same CES wave, not temporal or external validation.",
       "No respondent-level predictions or records are exported.",
       "MAM is a bin-midpoint approximation; ERPS is an ordinal distributional uncertainty feature.",
       "WLS uses Monthly blended weights; this is not a full design-based survey variance estimator.",
       "Results are predictive associations, not causal effects; country-specific estimates can be noisy."
      ]}
    out=ROOT/"outputs"/"psychobusiness_leave_one_country_out_wave81.json"
    out.parent.mkdir(exist_ok=True);out.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps({"status":report["status"],"n":len(d),"countries":len(countries),"outcomes":len(OUTCOMES),"output":str(out.relative_to(ROOT))}))
if __name__=="__main__":main()


# Reproducibility note: this analysis is exploratory unless its protocol and
# external validation criteria have been independently registered and reviewed.
