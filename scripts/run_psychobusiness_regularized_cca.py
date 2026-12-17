#!/usr/bin/env python3
"""Out-of-sample regularized CCA bridge between CES Background and Monthly wave 81."""
from __future__ import annotations
import json
import os
from pathlib import Path
import numpy as np
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
BG=ROOT/"data"/"raw"/"ecb.CES_data_background.en.csv"
MO=ROOT/"data"/"raw"/"ecb.CES_data_2026_monthly.en.csv"
ID,COUNTRY,WAVE,WEIGHT="a0010","a0020","a0030","wgt"
WAVE_TO_RUN=os.getenv("CES_WAVE","81").strip()
BG_ITEMS=["b4010","b4020","b4050","b4100","b4150","b5010","b5020","b5030","b5040","b5050"]
KEYS={"b5020":{"1":"correct","2":"incorrect","3":"incorrect","4":"dont_know"},
      "b5030":{"1":"incorrect","2":"incorrect","3":"correct","4":"dont_know"},
      "b5040":{"1":"incorrect","2":"correct","3":"dont_know"},
      "b5050":{"1":"incorrect","2":"correct","3":"incorrect","4":"incorrect","5":"dont_know"}}
SPECIAL={"-888":None,"-999":"dont_know","-666":"prefer_not_to_answer",
         "-777":"not_applicable_unresolved","-555":"special_unresolved"}
FAMILIES={"price":[f"c1152_{i}" for i in range(1,11)],
          "home_price":[f"c2151_{i}" for i in range(1,11)],
          "income":[f"c3251_{i}" for i in range(1,11)]}
ASC=[10,9,8,7,6,5,4,3,2,1]
MID=np.array([-14.,-10.,-6.,-3.,-1.,1.,3.,6.,10.,14.])
ERPS_MAX=2.25
RIDGE_GRID=[0.01,0.03,0.1,0.3,1.0,3.0]
N_COMPONENTS=3
N_PERMUTATIONS=499
SEED=20261210

def clean_id(x):
    if pd.isna(x): return None
    s=str(x).strip()
    try:
        f=float(s)
        if np.isfinite(f) and f.is_integer(): return str(int(f))
    except (ValueError,TypeError): pass
    return s

def make_prob(frame):
    out={}
    for fam,cols in FAMILIES.items():
        mat=frame[[cols[i-1] for i in ASC]].apply(pd.to_numeric,errors="coerce").to_numpy(float)
        valid=np.isfinite(mat).all(axis=1)&((mat>=0)&(mat<=100)).all(axis=1)&np.isclose(mat.sum(axis=1),100,atol=1e-8,rtol=0)
        mam=np.full(len(frame),np.nan);erps=np.full(len(frame),np.nan)
        for i in np.flatnonzero(valid):
            p=mat[i]/100.;mam[i]=float(p@MID);cdf=np.cumsum(p)[:-1]
            erps[i]=float(np.sum(cdf*(1-cdf))/ERPS_MAX)
        out[f"{fam}_mam"]=mam;out[f"{fam}_erps"]=erps
    return pd.DataFrame(out)

def wmean_sd(x,w):
    mu=np.average(x,axis=0,weights=w)
    var=np.average((x-mu)**2,axis=0,weights=w)
    return mu,np.sqrt(np.maximum(var,0))

def transform_fit(x,w):
    mu,sd=wmean_sd(x,w)
    keep=sd>1e-10
    if not keep.any():raise ValueError("No variable variance in training block")
    return {"mu":mu[keep],"sd":sd[keep],"keep":keep}

def transform_apply(x,pars):
    return (x[:,pars["keep"]]-pars["mu"])/pars["sd"]

def inv_sqrt(mat):
    vals,vecs=np.linalg.eigh(mat)
    vals=np.maximum(vals,1e-10)
    return (vecs*(1/np.sqrt(vals)))@vecs.T

def fit_cca(x,y,w,ridge):
    sw=w.sum()
    cxx=(x.T*w)@x/sw
    cyy=(y.T*w)@y/sw
    cxy=(x.T*w)@y/sw
    ix=inv_sqrt(cxx+ridge*np.eye(cxx.shape[0]))
    iy=inv_sqrt(cyy+ridge*np.eye(cyy.shape[0]))
    u,s,vt=np.linalg.svd(ix@cxy@iy,full_matrices=False)
    k=min(N_COMPONENTS,len(s))
    wx=ix@u[:,:k];wy=iy@vt.T[:,:k]
    return wx,wy,s[:k].tolist()

def wcorr(a,b,w):
    ma=np.average(a,weights=w);mb=np.average(b,weights=w)
    va=np.average((a-ma)**2,weights=w);vb=np.average((b-mb)**2,weights=w)
    if va<=1e-14 or vb<=1e-14:return 0.0
    return float(np.average((a-ma)*(b-mb),weights=w)/np.sqrt(va*vb))

def stratified_split(country,frac,seed):
    rng=np.random.default_rng(seed);train=[];test=[]
    for code in sorted(pd.Series(country).astype(str).unique()):
        ix=np.flatnonzero(np.asarray(country).astype(str)==code)
        rng.shuffle(ix);n=max(1,min(len(ix)-1,int(round(len(ix)*frac))))
        train.extend(ix[:n]);test.extend(ix[n:])
    return np.array(sorted(train)),np.array(sorted(test))

def fit_transform_pair(xraw,yraw,w):
    px=transform_fit(xraw,w);py=transform_fit(yraw,w)
    return transform_apply(xraw,px),transform_apply(yraw,py),px,py

def country_center_fit(x,y,w,country):
    means={}
    country=np.asarray(country).astype(str)
    for code in sorted(np.unique(country)):
        ix=np.flatnonzero(country==code)
        means[code]=(np.average(x[ix],axis=0,weights=w[ix]),
                     np.average(y[ix],axis=0,weights=w[ix]))
    return means

def country_center_apply(x,y,country,means):
    xc=np.empty_like(x,dtype=float);yc=np.empty_like(y,dtype=float)
    country=np.asarray(country).astype(str)
    for code in sorted(np.unique(country)):
        if code not in means:raise ValueError(f"Country {code} absent from training sample")
        ix=np.flatnonzero(country==code)
        xc[ix]=x[ix]-means[code][0]
        yc[ix]=y[ix]-means[code][1]
    return xc,yc

def tune_ridge(xraw,yraw,w,country,seed):
    tr,va=stratified_split(country,0.8,seed+11)
    scores={}
    for lam in RIDGE_GRID:
        means=country_center_fit(xraw[tr],yraw[tr],w[tr],np.asarray(country)[tr])
        xtr0,ytr0=country_center_apply(xraw[tr],yraw[tr],np.asarray(country)[tr],means)
        xva0,yva0=country_center_apply(xraw[va],yraw[va],np.asarray(country)[va],means)
        xtr,ytr,px,py=fit_transform_pair(xtr0,ytr0,w[tr])
        xva=transform_apply(xva0,px);yva=transform_apply(yva0,py)
        wx,wy,_=fit_cca(xtr,ytr,w[tr],lam)
        scores[str(lam)]=wcorr(xva@wx[:,0],yva@wy[:,0],w[va])
    best=max(RIDGE_GRID,key=lambda z:scores[str(z)])
    return best,scores

def holm(p):
    p=np.asarray(p,float);m=len(p);order=np.argsort(p);adj=np.empty(m);running=0.
    for rank,ix in enumerate(order):
        val=min(1.,(m-rank)*p[ix]);running=max(running,val);adj[ix]=running
    return adj.tolist()

def structure_correlations(x,scores,w,names,top_n):
    rows=[]
    for j in range(scores.shape[1]):
        vals=[{"feature":str(names[i]),"correlation":wcorr(x[:,i],scores[:,j],w)}
              for i in range(x.shape[1])]
        vals.sort(key=lambda z:abs(z["correlation"]),reverse=True)
        rows.append(vals[:top_n])
    return rows

def run_mode(xraw,yraw,w,country,mode,x_names,y_names,seed):
    tr,te=stratified_split(country,0.7,seed+23)
    ridge,tuning=tune_ridge(xraw[tr],yraw[tr],w[tr],np.asarray(country)[tr],seed)
    means=country_center_fit(xraw[tr],yraw[tr],w[tr],np.asarray(country)[tr])
    xtr0,ytr0=country_center_apply(xraw[tr],yraw[tr],np.asarray(country)[tr],means)
    xte0,yte0=country_center_apply(xraw[te],yraw[te],np.asarray(country)[te],means)
    xtr,ytr,px,py=fit_transform_pair(xtr0,ytr0,w[tr])
    xte=transform_apply(xte0,px);yte=transform_apply(yte0,py)
    kept_x=np.asarray(x_names)[px["keep"]].tolist()
    kept_y=np.asarray(y_names)[py["keep"]].tolist()
    wx,wy,train_singular=fit_cca(xtr,ytr,w[tr],ridge)
    k=wx.shape[1]
    train_scores_x=xtr@wx;train_scores_y=ytr@wy
    test_scores_x=xte@wx;test_scores_y=yte@wy
    train_structure={"background":structure_correlations(xtr,train_scores_x,w[tr],kept_x,12),
                     "monthly_probability":structure_correlations(ytr,train_scores_y,w[tr],kept_y,len(kept_y))}
    # Orient each pair so its largest absolute Monthly structure loading is positive;
    # this makes signs comparable across independent split replications.
    for j in range(k):
        if train_structure["monthly_probability"][j][0]["correlation"] < 0:
            wx[:,j]*=-1;wy[:,j]*=-1
    train_scores_x=xtr@wx;train_scores_y=ytr@wy
    test_scores_x=xte@wx;test_scores_y=yte@wy
    train_structure={"background":structure_correlations(xtr,train_scores_x,w[tr],kept_x,12),
                     "monthly_probability":structure_correlations(ytr,train_scores_y,w[tr],kept_y,len(kept_y))}
    test_structure={"background":structure_correlations(xte,test_scores_x,w[te],kept_x,len(kept_x)),
                    "monthly_probability":structure_correlations(yte,test_scores_y,w[te],kept_y,len(kept_y))}
    train_corr=[wcorr(train_scores_x[:,j],train_scores_y[:,j],w[tr]) for j in range(k)]
    test_corr=[wcorr(test_scores_x[:,j],test_scores_y[:,j],w[te]) for j in range(k)]
    # Diagnostic only: evaluate every predeclared ridge candidate on the same
    # untouched outer test split. The candidate is never selected from test scores;
    # the primary lambda remains the one selected by inner validation above.
    outer_test_grid={}
    for candidate in RIDGE_GRID:
        wx_candidate,wy_candidate,_=fit_cca(xtr,ytr,w[tr],candidate)
        sx_candidate=xte@wx_candidate
        sy_candidate=yte@wy_candidate
        candidate_corr=[wcorr(sx_candidate[:,j],sy_candidate[:,j],w[te])
                        for j in range(min(sx_candidate.shape[1],sy_candidate.shape[1]))]
        outer_test_grid[str(candidate)]={
            "test_canonical_correlations":candidate_corr,
            "selected_by_inner_validation":bool(np.isclose(candidate,ridge)),
            "selection_rule":"inner_validation_only; outer_test_scores_are_sensitivity_diagnostics",
        }
    rng=np.random.default_rng(seed+101)
    null=np.zeros((N_PERMUTATIONS,k))
    countries=np.asarray(country)[te].astype(str)
    for b in range(N_PERMUTATIONS):
        perm=np.arange(len(te))
        for code in sorted(np.unique(countries)):
            ix=np.flatnonzero(countries==code)
            perm[ix]=rng.permutation(ix)
        for j in range(k):
            null[b,j]=wcorr(test_scores_x[:,j],test_scores_y[perm,j],w[te])
    pvals=[float((1+np.sum(null[:,j]>=test_corr[j]))/(N_PERMUTATIONS+1)) for j in range(k)]
    return {
        "seed":int(seed),"mode":mode,"train_n":int(len(tr)),"test_n":int(len(te)),
        "train_countries":len(np.unique(np.asarray(country)[tr])),
        "test_countries":len(np.unique(np.asarray(country)[te])),
        "selected_ridge":float(ridge),"inner_validation_first_component_correlations":tuning,
        "training_canonical_correlations":train_corr,
        "test_canonical_correlations":test_corr,
        "outer_test_ridge_grid_sensitivity":outer_test_grid,
        "training_structure_correlations_top_features":train_structure,
        "test_structure_correlations_top_features":test_structure,
        "permutation_p_values_within_country":pvals,
        "holm_adjusted_permutation_p_values":holm(pvals),
        "permutation_replicates":N_PERMUTATIONS,
        "training_singular_values":train_singular,
        "guardrail":"Only outer-test canonical correlations are used to assess cross-block generalization; training correlations are descriptive."
    }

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
    if mo[ID].duplicated().any():raise ValueError("Duplicate Monthly wave-81 respondent IDs")
    mo[WEIGHT]=pd.to_numeric(mo[WEIGHT],errors="coerce")
    prob=make_prob(mo);mo=pd.concat([mo.reset_index(drop=True),prob],axis=1)
    linked=mo.merge(bg,on=ID,how="inner",validate="one_to_one")
    ycols=list(prob.columns)
    complete=linked[BG_ITEMS+ycols+[COUNTRY,WEIGHT]].notna().all(axis=1)&linked[WEIGHT].gt(0)
    x=linked.loc[complete].copy().reset_index(drop=True)
    if len(x)<2000:raise ValueError(f"Too few linked complete cases: {len(x)}")
    # Fixed one-hot vocabulary is created before the outer split; only train data estimate centering/scaling.
    bgx=pd.get_dummies(x[BG_ITEMS].astype(str),columns=BG_ITEMS,dtype=float)
    yx=x[ycols].astype(float)
    country=x[COUNTRY].astype(str).to_numpy()
    w=x[WEIGHT].astype(float).to_numpy()
    split_seeds=[20261210,20261211,20261212]
    results={}
    for mode,weights in [("weighted_WGT",w),("unweighted",np.ones(len(x)))]:
        runs=[run_mode(bgx.to_numpy(float),yx.to_numpy(float),weights,country,mode,
                       list(bgx.columns),ycols,seed) for seed in split_seeds]
        results[mode]={
            "split_runs":runs,
            "test_canonical_correlation_median_by_component":[
                float(np.median([r["test_canonical_correlations"][j] for r in runs]))
                for j in range(N_COMPONENTS)
            ],
            "test_canonical_correlation_range_by_component":[
                [float(min(r["test_canonical_correlations"][j] for r in runs)),
                 float(max(r["test_canonical_correlations"][j] for r in runs))]
                for j in range(N_COMPONENTS)
            ],
            "holm_adjusted_permutation_p_values_by_split":[r["holm_adjusted_permutation_p_values"] for r in runs],
            "outer_test_ridge_grid_median_by_component":{
                str(lam):[
                    float(np.median([r["outer_test_ridge_grid_sensitivity"][str(lam)]["test_canonical_correlations"][j] for r in runs]))
                    for j in range(N_COMPONENTS)
                ] for lam in RIDGE_GRID
            },
            "outer_test_ridge_grid_range_by_component":{
                str(lam):[
                    [float(min(r["outer_test_ridge_grid_sensitivity"][str(lam)]["test_canonical_correlations"][j] for r in runs)),
                     float(max(r["outer_test_ridge_grid_sensitivity"][str(lam)]["test_canonical_correlations"][j] for r in runs))]
                    for j in range(N_COMPONENTS)
                ] for lam in RIDGE_GRID
            },
            "outer_test_grid_note":"All candidates are evaluated on the same untouched outer test splits for sensitivity reporting only; lambda selection remains based exclusively on inner validation."
        }
    report={
        "status":"psychobusiness_regularized_cca_background_monthly_wave81",
        "wave":int(WAVE_TO_RUN),"monthly_raw_n":int(len(mo)),"linked_n":int(len(linked)),
        "complete_linked_n":int(len(x)),"complete_linked_pct_monthly":round(100*len(x)/len(mo),5),
        "countries":sorted(np.unique(country).tolist()),"background_variables":BG_ITEMS,
        "background_one_hot_columns":int(bgx.shape[1]),"monthly_probability_features":ycols,
        "outer_split":"Three 70/30 respondent-level splits stratified by country; country fixed effects are removed by weighted within-country centering; all centering/scaling and penalty tuning occur inside each training sample",
        "inner_tuning":"80/20 country-stratified split within outer training data; ridge selected by first canonical correlation in inner validation",
        "ridge_grid":RIDGE_GRID,"split_seeds":split_seeds,"permutation":"499 permutations of Monthly canonical scores within country in each untouched outer test sample",
        "results":results,
        "interpretation_limits":[
            "Background indicators are heterogeneous categorical responses, not a validated reflective scale.",
            "MAM expected changes are bin-midpoint approximations; ERPS is a distributional ordinal uncertainty statistic.",
            "Regularized CCA detects predictive association between blocks, not a common latent psychological construct.",
            "The outer test is a within-wave holdout from the same CES release, not external validation.",
            "Permutation tests preserve country strata but do not replace full design-based survey inference.",
            "Within-country centering removes between-country mean differences before CCA; the analysis targets within-country cross-block association.",
            "No causal interpretation, global index, household typology or individual prediction is produced.",
            "Only aggregate results are exported; no respondent-level scores or coordinates are saved."
        ]
    }
    out=ROOT/"outputs"/f"psychobusiness_regularized_cca_wave{WAVE_TO_RUN}.json"
    out.parent.mkdir(exist_ok=True);out.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps({"status":report["status"],"n":len(x),"countries":len(report["countries"]),"output":str(out.relative_to(ROOT))}))

if __name__=="__main__":main()
