#!/usr/bin/env python3
"""Leave-one-country-out transport of within-country Background–Monthly CCA directions."""
from __future__ import annotations
import json, os
from pathlib import Path
import numpy as np
import pandas as pd
from run_psychobusiness_regularized_cca import (
    ROOT, BG, MO, ID, COUNTRY, WAVE, WEIGHT, BG_ITEMS, KEYS, SPECIAL,
    FAMILIES, WAVE_TO_RUN, make_prob, clean_id, country_center_fit,
    country_center_apply, fit_transform_pair, fit_cca, tune_ridge,
    wcorr, structure_correlations, holm, N_COMPONENTS, N_PERMUTATIONS, SEED
)

def run_loco_mode(xraw,yraw,w,country,x_names,y_names,mode):
    out=[]
    country=np.asarray(country).astype(str)
    for fold,heldout in enumerate(sorted(np.unique(country))):
        te=np.flatnonzero(country==heldout)
        tr=np.flatnonzero(country!=heldout)
        ridge,tuning=tune_ridge(xraw[tr],yraw[tr],w[tr],country[tr],SEED+fold*17)
        train_means=country_center_fit(xraw[tr],yraw[tr],w[tr],country[tr])
        xtr0,ytr0=country_center_apply(xraw[tr],yraw[tr],country[tr],train_means)
        # Test-country centering uses only the held-out country's marginal means;
        # canonical directions and all scale/penalty parameters remain training-only.
        test_means=country_center_fit(xraw[te],yraw[te],w[te],country[te])
        xte0,yte0=country_center_apply(xraw[te],yraw[te],country[te],test_means)
        xtr,ytr,px,py=fit_transform_pair(xtr0,ytr0,w[tr])
        xte=transform_apply(xte0,px);yte=transform_apply(yte0,py)
        kept_x=np.asarray(x_names)[px["keep"]].tolist()
        kept_y=np.asarray(y_names)[py["keep"]].tolist()
        wx,wy,train_singular=fit_cca(xtr,ytr,w[tr],ridge)
        k=wx.shape[1]
        train_sx=xtr@wx;train_sy=ytr@wy
        train_monthly=structure_correlations(ytr,train_sy,w[tr],kept_y,len(kept_y))
        for j in range(k):
            if train_monthly[j][0]["correlation"]<0:
                wx[:,j]*=-1;wy[:,j]*=-1
        test_sx=xte@wx;test_sy=yte@wy
        test_corr=[wcorr(test_sx[:,j],test_sy[:,j],w[te]) for j in range(k)]
        test_structure={
            "background":structure_correlations(xte,test_sx,w[te],kept_x,len(kept_x)),
            "monthly_probability":structure_correlations(yte,test_sy,w[te],kept_y,len(kept_y))
        }
        rng=np.random.default_rng(SEED+fold*101)
        null=np.zeros((N_PERMUTATIONS,k))
        for b in range(N_PERMUTATIONS):
            perm=rng.permutation(len(te))
            for j in range(k):
                null[b,j]=wcorr(test_sx[:,j],test_sy[perm,j],w[te])
        pvals=[float((1+np.sum(null[:,j]>=test_corr[j]))/(N_PERMUTATIONS+1)) for j in range(k)]
        out.append({
            "held_out_country":heldout,"train_n":int(len(tr)),"test_n":int(len(te)),
            "ridge":float(ridge),"inner_validation_first_component_correlations":tuning,
            "training_canonical_correlations":[wcorr(train_sx[:,j],train_sy[:,j],w[tr]) for j in range(k)],
            "test_canonical_correlations":test_corr,
            "permutation_p_values":pvals,"holm_adjusted_p_values":holm(pvals),
            "test_structure_correlations":test_structure,
            "training_singular_values":train_singular
        })
    summary=[]
    for j in range(N_COMPONENTS):
        vals=[r["test_canonical_correlations"][j] for r in out]
        ps=[r["holm_adjusted_p_values"][j] for r in out]
        summary.append({
            "component":j+1,"median_test_correlation":float(np.median(vals)),
            "range_test_correlation":[float(min(vals)),float(max(vals))],
            "countries_positive":int(sum(v>0 for v in vals)),
            "countries_holm_p_lt_05":int(sum(p<0.05 for p in ps)),
            "countries_holm_p_lt_01":int(sum(p<0.01 for p in ps))
        })
    return {"mode":mode,"folds":out,"summary_by_component":summary}

def transform_apply(x,pars):
    return (x[:,pars["keep"]]-pars["mu"])/pars["sd"]

def main():
    bg=pd.read_csv(BG,usecols=[ID]+BG_ITEMS,dtype=str,low_memory=False)
    bg[ID]=bg[ID].map(clean_id)
    if bg[ID].duplicated().any():raise ValueError("Duplicate Background respondent IDs")
    for v in BG_ITEMS:
        s=bg[v].astype("string").str.strip()
        if v in KEYS:
            mapped=s.map(KEYS[v]);mapped=mapped.mask(s.eq("-999"),"dont_know");bg[v]=mapped
        else:bg[v]=s.replace(SPECIAL)
    mo_cols=[ID,COUNTRY,WAVE,WEIGHT]+[c for z in FAMILIES.values() for c in z]
    mo=pd.read_csv(MO,usecols=mo_cols,dtype=str,low_memory=False)
    mo[ID]=mo[ID].map(clean_id);mo[WAVE]=mo[WAVE].astype(str).str.strip()
    mo=mo.loc[mo[WAVE].eq(WAVE_TO_RUN)].copy()
    if mo[ID].duplicated().any():raise ValueError("Duplicate Monthly respondent IDs in selected wave")
    mo[WEIGHT]=pd.to_numeric(mo[WEIGHT],errors="coerce")
    prob=make_prob(mo);mo=pd.concat([mo.reset_index(drop=True),prob],axis=1)
    linked=mo.merge(bg,on=ID,how="inner",validate="one_to_one")
    ycols=list(prob.columns)
    complete=linked[BG_ITEMS+ycols+[COUNTRY,WEIGHT]].notna().all(axis=1)&linked[WEIGHT].gt(0)
    x=linked.loc[complete].copy().reset_index(drop=True)
    if len(x)<5000:raise ValueError(f"Too few complete linked cases: {len(x)}")
    bgx=pd.get_dummies(x[BG_ITEMS].astype(str),columns=BG_ITEMS,dtype=float)
    yx=x[ycols].astype(float)
    country=x[COUNTRY].astype(str).to_numpy()
    w=x[WEIGHT].astype(float).to_numpy()
    results={
        "weighted":run_loco_mode(bgx.to_numpy(float),yx.to_numpy(float),w,country,list(bgx.columns),ycols,"weighted_WGT"),
        "unweighted":run_loco_mode(bgx.to_numpy(float),yx.to_numpy(float),np.ones(len(x)),country,list(bgx.columns),ycols,"unweighted")
    }
    report={
        "status":"psychobusiness_loco_regularized_cca",
        "wave":int(WAVE_TO_RUN),"monthly_raw_n":int(len(mo)),"linked_n":int(len(linked)),
        "complete_linked_n":int(len(x)),"countries":sorted(np.unique(country).tolist()),
        "background_variables":BG_ITEMS,"background_one_hot_columns":int(bgx.shape[1]),
        "monthly_probability_features":ycols,
        "design":"Leave one country out; ridge tuning and feature scaling use the ten training countries only; test block is centered within held-out country using its own marginal means to target within-country association transport.",
        "permutation":"499 permutations of Monthly test canonical scores within the held-out country; Holm correction across three components within country.",
        "results":results,
        "interpretation_limits":[
            "This tests transport of within-country association directions to an unseen country, not prospective individual-level prediction.",
            "Held-out-country centering uses test-sample block means; it does not use held-out cross-block covariance to fit directions.",
            "CCA directions are optimized associations between heterogeneous blocks, not reflective latent factors.",
            "Permutation tests do not replace full CES design-based variance estimation.",
            "No individual scores, respondent IDs or predictions are exported."
        ]
    }
    out=ROOT/"outputs"/f"psychobusiness_loco_cca_wave{WAVE_TO_RUN}.json"
    out.parent.mkdir(exist_ok=True);out.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps({"status":report["status"],"wave":report["wave"],"n":len(x),"countries":len(report["countries"]),"output":str(out.relative_to(ROOT))}))

if __name__=="__main__":main()


# Reproducibility note: CCA directions are statistical bridges, not latent psychological factors.
