#!/usr/bin/env python3
"""Country-stratified bootstrap uncertainty for the held-out CES CCA bridge."""
from __future__ import annotations
import importlib.util
import json
import os
from pathlib import Path
import numpy as np
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/"scripts"/"run_psychobusiness_regularized_cca.py"
SPEC=importlib.util.spec_from_file_location("cca_base",BASE)
M=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(M)
WAVE=os.getenv("CES_WAVE","81").strip()
B=int(os.getenv("CCA_BOOTSTRAPS","199"))
SEED=20261210

def stratified_resample(indices,country,rng):
    indices=np.asarray(indices,dtype=int);country=np.asarray(country).astype(str)
    out=[]
    for code in sorted(np.unique(country[indices])):
        pool=indices[country[indices]==code]
        out.extend(rng.choice(pool,size=len(pool),replace=True).tolist())
    return np.asarray(out,dtype=int)

def prep():
    bg=pd.read_csv(M.BG,usecols=[M.ID]+M.BG_ITEMS,dtype=str,low_memory=False)
    bg[M.ID]=bg[M.ID].map(M.clean_id)
    if bg[M.ID].duplicated().any():raise ValueError("Duplicate Background respondent IDs")
    for v in M.BG_ITEMS:
        s=bg[v].astype("string").str.strip()
        if v in M.KEYS:
            mapped=s.map(M.KEYS[v]);mapped=mapped.mask(s.eq("-999"),"dont_know");bg[v]=mapped
        else:bg[v]=s.replace(M.SPECIAL)
    cols=[M.ID,M.COUNTRY,M.WAVE,M.WEIGHT]+[c for z in M.FAMILIES.values() for c in z]
    mo=pd.read_csv(M.MO,usecols=cols,dtype=str,low_memory=False)
    mo[M.ID]=mo[M.ID].map(M.clean_id);mo[M.WAVE]=mo[M.WAVE].astype(str).str.strip()
    mo=mo.loc[mo[M.WAVE].eq(WAVE)].copy()
    if mo[M.ID].duplicated().any():raise ValueError("Duplicate Monthly wave respondent IDs")
    mo[M.WEIGHT]=pd.to_numeric(mo[M.WEIGHT],errors="coerce")
    prob=M.make_prob(mo);mo=pd.concat([mo.reset_index(drop=True),prob],axis=1)
    linked=mo.merge(bg,on=M.ID,how="inner",validate="one_to_one")
    ycols=list(prob.columns)
    complete=linked[M.BG_ITEMS+ycols+[M.COUNTRY,M.WEIGHT]].notna().all(axis=1)&linked[M.WEIGHT].gt(0)
    x=linked.loc[complete].copy().reset_index(drop=True)
    bx=pd.get_dummies(x[M.BG_ITEMS].astype(str),columns=M.BG_ITEMS,dtype=float)
    return bx.to_numpy(float),x[ycols].astype(float).to_numpy(),list(bx.columns),ycols,x[M.COUNTRY].astype(str).to_numpy(),x[M.WEIGHT].astype(float).to_numpy(),len(mo),len(linked)

def fit_bootstrap(xraw,yraw,w,country,x_names,y_names,seed):
    ridge,_=M.tune_ridge(xraw,yraw,w,country,seed+11)
    means=M.country_center_fit(xraw,yraw,w,country)
    xc,yc=M.country_center_apply(xraw,yraw,country,means)
    xz,yz,px,py=M.fit_transform_pair(xc,yc,w)
    wx,wy,singular=M.fit_cca(xz,yz,w,ridge)
    return ridge,means,px,py,wx,wy,singular

def structure_vectors(fit,xraw,yraw,w,country,x_names,y_names):
    ridge,means,px,py,wx,wy,singular=fit
    xc,yc=M.country_center_apply(xraw,yraw,country,means)
    xz=M.transform_apply(xc,px);yz=M.transform_apply(yc,py)
    sx=xz@wx;sy=yz@wy;k=wx.shape[1]
    xfull=np.zeros((len(x_names),k));yfull=np.zeros((len(y_names),k))
    xkeep=np.flatnonzero(px["keep"]);ykeep=np.flatnonzero(py["keep"])
    for j in range(k):
        for q,i in enumerate(xkeep):xfull[i,j]=M.wcorr(xz[:,q],sx[:,j],w)
        for q,i in enumerate(ykeep):yfull[i,j]=M.wcorr(yz[:,q],sy[:,j],w)
    mat=np.vstack([xfull,yfull])
    norms=np.sqrt(np.sum(mat**2,axis=0));norms=np.where(norms>1e-12,norms,1.0)
    return mat/norms

def align_fit_to_reference(fit,reference,xraw,yraw,w,country,x_names,y_names):
    from itertools import permutations
    ridge,means,px,py,wx,wy,singular=fit
    current=structure_vectors(fit,xraw,yraw,w,country,x_names,y_names)
    k=wx.shape[1]
    best=None;best_score=-np.inf
    for perm in permutations(range(k)):
        score=sum(abs(float(reference[:,j]@current[:,perm[j]])) for j in range(k))
        if score>best_score:best_score=score;best=perm
    wx=wx[:,best];wy=wy[:,best];singular=[singular[j] for j in best]
    aligned=(ridge,means,px,py,wx,wy,singular)
    aligned_vectors=structure_vectors(aligned,xraw,yraw,w,country,x_names,y_names)
    for j in range(k):
        if float(reference[:,j]@aligned_vectors[:,j])<0:
            wx[:,j]*=-1;wy[:,j]*=-1
    return (ridge,means,px,py,wx,wy,singular)

def score_test(xraw,yraw,w,country,fit,x_names,y_names):
    ridge,means,px,py,wx,wy,singular=fit
    xc,yc=M.country_center_apply(xraw,yraw,country,means)
    xz=M.transform_apply(xc,px);yz=M.transform_apply(yc,py)
    sx=xz@wx;sy=yz@wy
    corr=[M.wcorr(sx[:,j],sy[:,j],w) for j in range(sx.shape[1])]
    xs=M.structure_correlations(xz,sx,w,np.asarray(x_names)[px["keep"]],int(px["keep"].sum()))
    ys=M.structure_correlations(yz,sy,w,np.asarray(y_names)[py["keep"]],int(py["keep"].sum()))
    return corr,xs,ys

def summarize(values):
    a=np.asarray(values,float)
    return {"median":float(np.nanmedian(a)),"percentile_2_5":float(np.nanquantile(a,.025)),
            "percentile_97_5":float(np.nanquantile(a,.975))}

def main():
    x,y,xnames,ynames,country,w,raw_n,linked_n=prep()
    tr,te=M.stratified_split(country,.7,SEED+23)
    all_results={}
    for mode,weights in [("weighted_WGT",w),("unweighted",np.ones(len(w)))]:
        fit=fit_bootstrap(x[tr],y[tr],weights[tr],country[tr],xnames,ynames,SEED)
        reference=structure_vectors(fit,x[tr],y[tr],weights[tr],country[tr],xnames,ynames)
        base_corr,base_x,base_y=score_test(x[te],y[te],weights[te],country[te],fit,xnames,ynames)
        rng=np.random.default_rng(SEED+(0 if mode=="weighted_WGT" else 10000))
        corr_draws=[];ridge_draws=[];x_draws=[];y_draws=[];failures=0;error_examples=[]
        for b in range(B):
            try:
                btr=stratified_resample(tr,country,rng);bte=stratified_resample(te,country,rng)
                bfit=fit_bootstrap(x[btr],y[btr],weights[btr],country[btr],xnames,ynames,SEED+1000+b)
                bfit=align_fit_to_reference(bfit,reference,x[btr],y[btr],weights[btr],country[btr],xnames,ynames)
                bc,bx,by=score_test(x[bte],y[bte],weights[bte],country[bte],bfit,xnames,ynames)
                corr_draws.append(bc);ridge_draws.append(bfit[0])
                x_draws.append(bx);y_draws.append(by)
            except Exception as exc:
                failures+=1
                if len(error_examples)<5:error_examples.append(repr(exc))
        if len(corr_draws)<max(50,int(.7*B)):
            raise RuntimeError(f"Too few successful bootstrap replicates for {mode}: {len(corr_draws)}/{B}; examples={error_examples}")
        corr_arr=np.asarray(corr_draws,float)
        component_results=[]
        for j in range(corr_arr.shape[1]):
            component_results.append({
                "component":j+1,"outer_test_correlation":float(base_corr[j]),
                "bootstrap_95_percentile_interval":summarize(corr_arr[:,j]),
                "bootstrap_positive_fraction":float(np.mean(corr_arr[:,j]>0))
            })
        # Feature-level structure uncertainty; components are ordered by canonical singular value.
        feature_results={"background":[],"monthly_probability":[]}
        for block,draws,base in [("background",x_draws,base_x),("monthly_probability",y_draws,base_y)]:
            names=[z["feature"] for z in base[0]]
            for j in range(min(2,len(base))):
                for name in names:
                    vals=[]
                    for rep in draws:
                        match={z["feature"]:z["correlation"] for z in rep[j]}
                        if name in match: vals.append(match[name])
                    if vals:
                        baseval=next(z["correlation"] for z in base[j] if z["feature"]==name)
                        feature_results[block].append({
                            "component":j+1,"feature":name,"reference_test_structure":float(baseval),
                            "bootstrap_95_percentile_interval":summarize(vals),
                            "same_sign_fraction":float(np.mean(np.sign(vals)==np.sign(baseval)))
                        })
        all_results[mode]={
            "outer_split":"70/30 country-stratified respondent split; both training and test respondents resampled within country",
            "base_selected_ridge":float(fit[0]),
            "bootstrap_selected_ridge_frequency":{str(v):int(ridge_draws.count(v)) for v in sorted(set(ridge_draws))},
            "successful_replicates":len(corr_draws),"failed_replicates":failures,
            "test_component_uncertainty":component_results,
            "structure_uncertainty_first_two_components":feature_results,
            "interpretation":"Percentile intervals combine country-stratified training-estimation and held-out-test sampling uncertainty, conditional on this outer split and the selected feature representation. Canonical components are aligned to the reference training structure by permutation and sign agreement across the concatenated Background/Monthly structure vectors; continuous rotations within near-degenerate subspaces remain a limitation."
        }
    report={
        "status":"psychobusiness_cca_country_stratified_bootstrap",
        "wave":int(WAVE),"monthly_raw_n":int(raw_n),"linked_n":int(linked_n),
        "complete_linked_n":int(len(x)),"countries":sorted(np.unique(country).tolist()),
        "bootstrap_replicates_requested":B,"seed":SEED,"outer_split_seed":SEED+23,
        "results":all_results,
        "guardrails":[
            "Bootstrap resampling is stratified within country and does not resample countries; it quantifies respondent-level sampling and estimation uncertainty conditional on the CES country set.",
            "This is not an external validation or causal test.",
            "Canonical component signs are arbitrary; sign orientation is fixed using training Monthly structure.",
            "Components are ordered by singular value; component crossing/rotation is not fully resolved by sign orientation alone.",
            "No respondent-level scores or records are exported."
        ]
    }
    out=ROOT/"outputs"/f"psychobusiness_cca_bootstrap_wave{WAVE}.json"
    out.parent.mkdir(exist_ok=True);out.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps({"status":report["status"],"wave":WAVE,"n":len(x),"countries":len(report["countries"]),"bootstrap":B,"output":str(out.relative_to(ROOT))}))

if __name__=="__main__":main()


# Reproducibility note: CCA directions are statistical bridges, not latent psychological factors.
