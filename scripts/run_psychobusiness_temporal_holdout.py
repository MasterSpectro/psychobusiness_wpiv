#!/usr/bin/env python3
"""Strict temporal holdout: train Background-to-Monthly models on wave 73, test on wave 81."""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.api as sm

ROOT=Path(__file__).resolve().parents[1]
BG=ROOT/"data"/"raw"/"ecb.CES_data_background.en.csv"
MO=ROOT/"data"/"raw"/"ecb.CES_data_2026_monthly.en.csv"
ID="a0010"; COUNTRY="a0020"; ROUND="a0030"; WEIGHT="wgt"
TRAIN_WAVE="73"; TEST_WAVE="81"
BGV=["b4010","b4020","b4050","b4100","b4150","b5010","b5020","b5030","b5040","b5050"]
FAMS={"price":[f"c1152_{i}" for i in range(1,11)],
      "home_price":[f"c2151_{i}" for i in range(1,11)],
      "income":[f"c3251_{i}" for i in range(1,11)]}
ASC=list(range(10,0,-1))
MID=np.array([-14.,-10.,-6.,-3.,-1.,1.,3.,6.,10.,14.])
ERPS_MAX=2.25
CORRECT={"b5020":"1","b5030":"3","b5040":"2","b5050":"2"}
DK={"b5020":"4","b5030":"4","b5040":"3","b5050":"5"}
SKIP={"-888","-999","-777","-666","-555"}
CAT=["b4010","b4020","b4050","b4100","b4150","b5010","knowledge_correct","knowledge_dk",COUNTRY]
OUTCOMES=[f"{fam}_{metric}" for fam in FAMS for metric in ("mam","erps")]

def clean_id(x):
    if pd.isna(x): return pd.NA
    s=str(x).strip()
    try:
        f=float(s)
        if np.isfinite(f) and f.is_integer(): return str(int(f))
    except (ValueError,TypeError): pass
    return s

def derive(row):
    p=np.asarray(row,float)
    if not np.all(np.isfinite(p)) or np.any(p<0) or np.any(p>100) or not np.isclose(p.sum(),100,atol=1e-8,rtol=0):
        return np.nan,np.nan
    q=p/100.0
    mam=float(q@MID)
    cdf=np.cumsum(q)[:-1]
    erps=float(np.sum(cdf*(1-cdf))/ERPS_MAX)
    return mam,erps

def weighted_metrics(y,pred,w):
    y=np.asarray(y,float);pred=np.asarray(pred,float);w=np.asarray(w,float)
    mean=float(np.average(y,weights=w))
    sse=float(np.sum(w*(y-pred)**2));sst=float(np.sum(w*(y-mean)**2))
    return {"weighted_r2":float(1-sse/sst) if sst>0 else None,
            "weighted_mae":float(np.average(np.abs(y-pred),weights=w)),
            "weighted_rmse":float(np.sqrt(np.average((y-pred)**2,weights=w)))}

def main():
    bg=pd.read_csv(BG,usecols=[ID]+BGV,dtype=str,low_memory=False)
    bg[ID]=bg[ID].map(clean_id);bg=bg.drop_duplicates(ID,keep="first")
    for v in BGV: bg[v]=bg[v].astype("string").str.strip()
    mo_cols=[ID,COUNTRY,ROUND,WEIGHT]+[c for cols in FAMS.values() for c in cols]
    mo=pd.read_csv(MO,usecols=mo_cols,dtype=str,low_memory=False)
    mo[ID]=mo[ID].map(clean_id);mo[ROUND]=mo[ROUND].astype(str).str.strip()
    mo[WEIGHT]=pd.to_numeric(mo[WEIGHT],errors="coerce")
    rows=[]
    for wave in [TRAIN_WAVE,TEST_WAVE]:
        m=mo.loc[mo[ROUND].eq(wave)].copy().reset_index(drop=True)
        m[COUNTRY]=m[COUNTRY].astype("string").str.strip()
        for fam,cols in FAMS.items():
            mat=m[[cols[i-1] for i in ASC]].apply(pd.to_numeric,errors="coerce").to_numpy(float)
            vals=[derive(r) for r in mat]
            m[f"{fam}_mam"]=[v[0] for v in vals]
            m[f"{fam}_erps"]=[v[1] for v in vals]
        d=m.merge(bg,on=ID,how="inner",validate="one_to_one")
        for v in ["b5020","b5030","b5040","b5050"]:
            d[v]=d[v].astype("string").str.strip().replace(list(SKIP),pd.NA)
            d[f"{v}_correct"]=d[v].eq(CORRECT[v]).astype(float)
            d.loc[d[v].isna(),f"{v}_correct"]=np.nan
            d[f"{v}_dk"]=d[v].eq(DK[v]).astype(float)
            d.loc[d[v].isna(),f"{v}_dk"]=np.nan
        d["knowledge_correct"]=d[[f"{v}_correct" for v in CORRECT]].sum(axis=1,min_count=4)
        d["knowledge_dk"]=d[[f"{v}_dk" for v in DK]].sum(axis=1,min_count=4)
        d["knowledge_correct"]=d["knowledge_correct"].astype("Int64").astype("string")
        d["knowledge_dk"]=d["knowledge_dk"].astype("Int64").astype("string")
        for v in ["b4010","b4020","b4050","b4100","b4150","b5010"]:
            d[v]=d[v].astype("string").str.strip().replace(list(SKIP),pd.NA)
        complete=d[OUTCOMES+CAT+[WEIGHT,ID]].notna().all(axis=1)&d[WEIGHT].gt(0)
        d=d.loc[complete].copy().reset_index(drop=True)
        d["wave"]=wave
        rows.append(d)
    train,test=rows
    if len(train)<1000 or len(test)<1000:
        raise ValueError(f"Insufficient temporal samples: train={len(train)}, test={len(test)}")
    overlap=set(train[ID].astype(str)) & set(test[ID].astype(str))
    test_new=test.loc[~test[ID].astype(str).isin(overlap)].copy()
    # Dummies are formed with a shared, explicit column schema; model fitting uses training rows only.
    combined=pd.concat([train[CAT],test[CAT]],ignore_index=True)
    Xall=pd.get_dummies(combined,columns=CAT,dtype=float,drop_first=True)
    Xtrain=Xall.iloc[:len(train)].copy()
    Xtest=Xall.iloc[len(train):].copy()
    # Remove levels absent from training; they cannot be estimated and would make X'WX rank deficient.
    full_cols=[c for c in Xtrain.columns if float(Xtrain[c].sum())>0]
    baseline_cols=[c for c in full_cols if c.startswith(f"{COUNTRY}_")]
    outputs={}
    for y in OUTCOMES:
        outcome={}
        for label,cols in [("country_only",baseline_cols),("background_plus_country",full_cols)]:
            xt=sm.add_constant(Xtrain[cols],has_constant="add")
            xv=sm.add_constant(Xtest[cols],has_constant="add")
            fit=sm.WLS(train[y].astype(float),xt,weights=train[WEIGHT].astype(float)).fit()
            pred=np.asarray(fit.predict(xv),float)
            outcome[label]={"train_n":int(len(train)),"train_weighted_r2":float(fit.rsquared),
                            "test_all":weighted_metrics(test[y],pred,test[WEIGHT])}
            if len(test_new):
                mask=~test[ID].astype(str).isin(overlap).to_numpy()
                outcome[label]["test_new_respondents"]=weighted_metrics(test.loc[mask,y],pred[mask],test.loc[mask,WEIGHT])
            else:
                outcome[label]["test_new_respondents"]=None
        base=outcome["country_only"]["test_all"]["weighted_r2"]
        full=outcome["background_plus_country"]["test_all"]["weighted_r2"]
        outcome["incremental_test_r2_vs_country_only"]=float(full-base) if base is not None and full is not None else None
        base_new=outcome["country_only"]["test_new_respondents"]["weighted_r2"] if outcome["country_only"]["test_new_respondents"] else None
        full_new=outcome["background_plus_country"]["test_new_respondents"]["weighted_r2"] if outcome["background_plus_country"]["test_new_respondents"] else None
        outcome["incremental_new_respondent_test_r2_vs_country_only"]=float(full_new-base_new) if base_new is not None and full_new is not None else None
        outputs[y]=outcome
    report={
      "status":"strict_temporal_holdout_wave73_to_wave81",
      "train_wave":int(TRAIN_WAVE),"test_wave":int(TEST_WAVE),
      "train_complete_n":int(len(train)),"test_complete_n":int(len(test)),
      "unique_train_ids":int(train[ID].nunique()),"unique_test_ids":int(test[ID].nunique()),
      "overlap_ids_train_test":int(len(overlap)),"new_test_respondents_n":int(len(test_new)),
      "countries_train":sorted(train[COUNTRY].astype(str).unique().tolist()),
      "countries_test":sorted(test[COUNTRY].astype(str).unique().tolist()),
      "outcomes":outputs,
      "guardrails":[
       "Wave 73 is the sole training wave; wave 81 is held out in calendar time.",
       "The test set is reported both for all eligible wave-81 respondents and for respondents not observed in training wave 73.",
       "This is temporal transport within the same CES programme, not independent external validation; Background measures are fixed respondent attributes and some respondents recur.",
       "Country-only is the baseline; the full model adds Background categories. The incremental test R2 is descriptive and may be negative.",
       "MAM uses fixed bin midpoints and is approximate; ERPS is an ordinal distributional uncertainty feature.",
       "WLS uses Monthly blended weights; this is not a complete design-based survey variance analysis.",
       "Associations and predictive performance do not establish causal effects; no individual predictions are exported."
      ]}
    out=ROOT/"outputs"/"psychobusiness_temporal_holdout_wave73_to_81.json"
    out.parent.mkdir(exist_ok=True);out.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps({"status":report["status"],"train_n":len(train),"test_n":len(test),
                      "overlap":len(overlap),"new_test_n":len(test_new),"outcomes":len(outputs),
                      "output":str(out.relative_to(ROOT))}))
if __name__=="__main__":main()


# Reproducibility note: this analysis is exploratory unless its protocol and
# external validation criteria have been independently registered and reviewed.
