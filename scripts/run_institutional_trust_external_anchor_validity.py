#!/usr/bin/env python3
"""Convergent/discriminant external-anchor audit for the CES institutional-trust block."""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import rankdata

ROOT=Path(__file__).resolve().parents[1]
BG=ROOT/"data"/"raw"/"ecb.CES_data_background.en.csv"
MO=ROOT/"data"/"raw"/"ecb.CES_data_2026_monthly.en.csv"
ID,COUNTRY,WAVE,WEIGHT="a0010","a0020","a0030","wgt"
TRUST=[f"c8011_{i}" for i in range(1,6)]
ANCHORS=["b4100","b4150"]
SPECIAL={"-888","-999","-666","-777","-555"}
SEED=20261210
B=499

def clean_id(x):
    if pd.isna(x):return None
    s=str(x).strip()
    try:
        f=float(s)
        if np.isfinite(f) and f.is_integer():return str(int(f))
    except (ValueError,TypeError):pass
    return s

def wcorr(x,y,w):
    x=np.asarray(x,float);y=np.asarray(y,float);w=np.asarray(w,float)
    ok=np.isfinite(x)&np.isfinite(y)&np.isfinite(w)&(w>0)
    x=x[ok];y=y[ok];w=w[ok]
    if len(x)<10:return None
    mx=np.average(x,weights=w);my=np.average(y,weights=w)
    vx=np.average((x-mx)**2,weights=w);vy=np.average((y-my)**2,weights=w)
    if vx<=1e-12 or vy<=1e-12:return None
    return float(np.average((x-mx)*(y-my),weights=w)/np.sqrt(vx*vy))

def weighted_spearman(x,y,w,country,within=True):
    x=np.asarray(x);y=np.asarray(y);country=np.asarray(country).astype(str)
    rx=np.empty(len(x));ry=np.empty(len(y))
    if within:
        for c in np.unique(country):
            ix=np.flatnonzero(country==c)
            rx[ix]=rankdata(x[ix],method="average")
            ry[ix]=rankdata(y[ix],method="average")
            rx[ix]-=np.average(rx[ix],weights=w[ix])
            ry[ix]-=np.average(ry[ix],weights=w[ix])
    else:
        rx=rankdata(x,method="average");ry=rankdata(y,method="average")
    return wcorr(rx,ry,w)

def bootstrap_ci(x,y,w,country,seed):
    rng=np.random.default_rng(seed);country=np.asarray(country).astype(str)
    vals=[]
    groups={c:np.flatnonzero(country==c) for c in np.unique(country)}
    for b in range(B):
        ix=np.concatenate([rng.choice(g,size=len(g),replace=True) for g in groups.values()])
        vals.append(weighted_spearman(np.asarray(x)[ix],np.asarray(y)[ix],np.asarray(w)[ix],country[ix],within=True))
    vals=np.asarray([v for v in vals if v is not None])
    return [float(np.quantile(vals,.025)),float(np.quantile(vals,.975))]

def main():
    bg=pd.read_csv(BG,usecols=[ID,COUNTRY]+ANCHORS,dtype=str,low_memory=False)
    bg[ID]=bg[ID].map(clean_id)
    if bg[ID].duplicated().any():raise ValueError("Duplicate Background respondent IDs")
    for v in ANCHORS:
        s=bg[v].astype("string").str.strip()
        s=s.mask(s.isin(SPECIAL))
        bg[v]=pd.to_numeric(s,errors="coerce")
    mo_cols=[ID,COUNTRY,WAVE,WEIGHT]+TRUST
    mo=pd.read_csv(MO,usecols=mo_cols,dtype=str,low_memory=False)
    mo[ID]=mo[ID].map(clean_id);mo[WAVE]=mo[WAVE].astype(str).str.strip()
    mo=mo.loc[mo[WAVE].eq("80")].copy()
    if mo[ID].duplicated().any():raise ValueError("Duplicate Monthly wave-80 respondent IDs")
    mo[WEIGHT]=pd.to_numeric(mo[WEIGHT],errors="coerce")
    for v in TRUST:
        s=mo[v].astype("string").str.strip().mask(mo[v].astype("string").str.strip().isin(SPECIAL))
        mo[v]=pd.to_numeric(s,errors="coerce")
    x=mo.merge(bg,on=ID,how="inner",validate="one_to_one",suffixes=("_monthly","_background"))
    country_raw=x[f"{COUNTRY}_monthly"].fillna(x[f"{COUNTRY}_background"])
    w=x[WEIGHT].to_numpy(float)
    complete=x[TRUST+ANCHORS].notna().all(axis=1)&np.isfinite(w)&(w>0)&country_raw.notna()
    x=x.loc[complete].reset_index(drop=True)
    country=country_raw.loc[complete].astype(str).to_numpy()
    w=x[WEIGHT].to_numpy(float)
    results=[]
    for item in TRUST:
        row={"institution_item":item}
        for anchor in ANCHORS:
            xx=x[item].to_numpy(float);yy=x[anchor].to_numpy(float)
            row[f"{anchor}_weighted_spearman_pooled"]=weighted_spearman(xx,yy,w,country,within=False)
            row[f"{anchor}_weighted_spearman_within_country"]=weighted_spearman(xx,yy,w,country,within=True)
            row[f"{anchor}_within_country_bootstrap_95_ci"]=bootstrap_ci(xx,yy,w,country,SEED+int(item.split("_")[-1])*101+(0 if anchor=="b4100" else 17))
            country_r={}
            for c in sorted(np.unique(country)):
                ix=np.flatnonzero(country==c)
                country_r[c]=weighted_spearman(xx[ix],yy[ix],w[ix],country[ix],within=False)
            vals=[v for v in country_r.values() if v is not None]
            row[f"{anchor}_country_correlation_median"]=float(np.median(vals))
            row[f"{anchor}_country_correlation_range"]=[float(min(vals)),float(max(vals))]
            row[f"{anchor}_country_correlations"]=country_r
        results.append(row)
    report={
        "status":"institutional_trust_external_anchor_validity_audit",
        "wave":80,"complete_linked_n":int(len(x)),"countries":sorted(np.unique(country).tolist()),
        "institutional_trust_items":TRUST,
        "external_anchors":{"b4100":"generalized interpersonal trust; single observed ordinal item",
                            "b4150":"perceived income inequality; single observed ordinal item"},
        "results":results,
        "interpretation_limits":[
            "These are external-anchor correlations, not a CFA with two latent factors.",
            "b4100 and b4150 remain single observed ordinal items; neither is promoted to a latent scale.",
            "Within-country weighted rank correlations reduce between-country composition effects.",
            "Bootstrap resampling is stratified within country but is not a full replication of the CES complex survey design.",
            "Convergent/discriminant evidence is judged by direction, magnitude, uncertainty and country stability, not a single threshold.",
            "No latent scores, respondent IDs or individual-level predictions are exported."
        ]
    }
    out=ROOT/"outputs"/"institutional_trust_external_anchor_validity_wave80.json"
    out.parent.mkdir(exist_ok=True);out.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps({"status":report["status"],"n":len(x),"countries":len(report["countries"]),"output":str(out.relative_to(ROOT))}))

if __name__=="__main__":main()
