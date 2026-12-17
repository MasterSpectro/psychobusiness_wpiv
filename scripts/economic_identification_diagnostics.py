#!/usr/bin/env python3
"""Exploratory economic-identification diagnostics on the frozen French M3 sample.

This script does not change the confirmatory specification. It exports aggregate
statistics only; respondent identifiers and row-level residuals are never written.
"""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path
import numpy as np
import pandas as pd
from linearmodels.panel import PanelOLS

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from scripts.run_wpiv import load_data, construct_features, add_group_stats, make_panel, yml

BASE=["c6120","c3010","c3110","income_q","age_2","age_3","age_4"]
NEEDED=["c6120_next","c6120","c1120","u_it","mu_loo","d_loo",
        "c3010","c3110","income_q","age_2","age_3","age_4","wgt"]

def weighted_corr(a,b,w):
    z=pd.DataFrame({"a":a,"b":b,"w":w}).replace([np.inf,-np.inf],np.nan).dropna()
    if len(z)<3 or z.w.sum()<=0: return None
    ma=np.average(z.a,weights=z.w); mb=np.average(z.b,weights=z.w)
    va=np.average((z.a-ma)**2,weights=z.w); vb=np.average((z.b-mb)**2,weights=z.w)
    if va<=0 or vb<=0: return None
    return float(np.average((z.a-ma)*(z.b-mb),weights=z.w)/np.sqrt(va*vb))

def within_support(x, variables):
    out={}
    for v in variables:
        g=x.groupby(level=0)[v]
        sd=g.std()
        nunique=g.nunique()
        repeated=g.size()
        eligible=repeated[repeated>=2].index
        sd2=sd.reindex(eligible).dropna()
        nu=nunique.reindex(eligible).fillna(0)
        out[v]={
          "respondents":int(g.ngroups),
          "respondents_with_2plus_observations":int(len(eligible)),
          "respondents_with_within_person_change":int((nu>1).sum()),
          "share_repeated_respondents_with_change":float((nu>1).mean()) if len(nu) else None,
          "median_within_person_sd":float(sd2.median()) if len(sd2) else None,
          "pooled_within_person_sd_unweighted":float(np.sqrt(sum(float(((grp-grp.mean())**2).sum()) for _,grp in g if len(grp)>1) /
              sum(len(grp)-1 for _,grp in g if len(grp)>1))) if any(len(grp)>1 for _,grp in g) else None
        }
    return out

def fit_model(x, predictors, weights=True, clusters=None):
    formula="c6120_next ~ 1 + "+" + ".join(predictors)+" + EntityEffects + TimeEffects"
    mod=PanelOLS.from_formula(formula,data=x,weights=x.wgt if weights else None,
                              drop_absorbed=True,check_rank=False)
    kw={"cov_type":"clustered","cluster_entity":True}
    if clusters is not None: kw={"cov_type":"clustered","clusters":clusters}
    return mod.fit(**kw)

def residualize(y, predictors, x):
    formula=y+" ~ 1"
    if predictors: formula+=" + "+" + ".join(predictors)
    formula+=" + EntityEffects + TimeEffects"
    model=PanelOLS.from_formula(formula,data=x,weights=x.wgt,drop_absorbed=True,check_rank=False)
    fit=model.fit()
    return fit.resids

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--config",default="config/study.yml")
    ap.add_argument("--out",default="outputs/economic_identification_diagnostics.json")
    args=ap.parse_args()
    cfg=yml((ROOT/args.config).resolve())
    raw=(ROOT/cfg.get("raw_dir","data/raw")).resolve()
    out=(ROOT/args.out).resolve()
    out.parent.mkdir(parents=True,exist_ok=True)

    data,_=load_data(raw)
    d=construct_features(data)
    d,_=add_group_stats(d)
    panel=make_panel(d)
    sample=panel.dropna(subset=NEEDED).copy()
    sample=sample.loc[sample.wgt>0].set_index(["a0010","wave"]).sort_index()
    if sample.empty: raise RuntimeError("Frozen French M3 complete-case sample is empty.")

    specs={
      "M0":BASE,
      "M1":BASE+["c1120"],
      "M2":BASE+["c1120","u_it"],
      "M3":BASE+["c1120","u_it","mu_loo","d_loo"]
    }
    models={}
    for name,preds in specs.items():
        fit=fit_model(sample,preds)
        models[name]={"nobs":int(fit.nobs),"respondents":int(sample.index.get_level_values(0).nunique()),
          "waves":int(sample.index.get_level_values(1).nunique()),
          "within_r2":float(fit.rsquared_within),
          "params":{k:float(v) for k,v in fit.params.items()},
          "respondent_clustered_se":{k:float(v) for k,v in fit.std_errors.items()},
          "respondent_clustered_p":{k:float(v) for k,v in fit.pvalues.items()}}
    incremental={}
    for label,fit_name,terms in [
      ("C1120_given_M0","M1",["c1120"]),
      ("U_it_given_M1","M2",["u_it"]),
      ("mu_and_D_given_M2","M3",["mu_loo","d_loo"])
    ]:
        fit=fit_model(sample,specs[fit_name])
        present=[t for t in terms if t in fit.params.index]
        if present:
            b=fit.params.loc[present].to_numpy(float)
            cov=fit.cov.loc[present,present].to_numpy(float)
            wald=float(b.T@np.linalg.pinv(cov)@b)
            from scipy.stats import chi2
            incremental[label]={"terms":present,"wald_chi2":wald,"df":len(present),
              "p_value":float(chi2.sf(wald,len(present))),
              "delta_within_r2_vs_previous":float(models[fit_name]["within_r2"]-
                models[{"M1":"M0","M2":"M1","M3":"M2"}[fit_name]]["within_r2"])}
        else: incremental[label]={"status":"absorbed_or_unavailable"}

    variables=["c1120","u_it","mu_loo","d_loo","c6120_next"]
    support=within_support(sample,variables)
    cell=sample.reset_index().groupby(["wave","income_q"],observed=True).agg(
      n=("a0010","size"),sum_w=("wgt","sum"),sum_w2=("wgt",lambda z:float(np.square(z).sum())),
      d_mean=("d_loo","mean"),d_sd=("d_loo","std")).reset_index()
    cell["n_eff"]=cell.sum_w**2/cell.sum_w2
    cell_count={
      "cells":int(len(cell)),"respondent_wave_rows":int(len(sample)),
      "median_cell_rows":float(cell.n.median()),"min_cell_rows":int(cell.n.min()),
      "median_effective_n":float(cell.n_eff.median()),"min_effective_n":float(cell.n_eff.min()),
      "cells_with_d_variation":int((cell.d_sd.fillna(0)>0).sum()),
      "median_within_cell_sd_d":float(cell.d_sd.median()) if cell.d_sd.notna().any() else None,
      "between_cell_sd_of_cell_mean_d":float(cell.d_mean.std()) if cell.d_mean.notna().sum()>1 else None
    }

    # Residualize U and C1120 against each other and the complete control/FE set.
    other_controls=["c6120","c3010","c3110","income_q","age_2","age_3","age_4"]
    ru=residualize("u_it",["c1120"]+other_controls,sample)
    rc=residualize("c1120",["u_it"]+other_controls,sample)
    ru_common=residualize("u_it",other_controls,sample)
    rc_common=residualize("c1120",other_controls,sample)
    partial={
      "residual_sd_U_after_C1120_controls_respondent_FE_wave_FE":float(ru.std()),
      "residual_sd_C1120_after_U_controls_respondent_FE_wave_FE":float(rc.std()),
      "weighted_partial_corr_U_C1120_after_controls_and_two_way_FE":weighted_corr(ru_common,rc_common,sample.wgt),
      "within_weighted_corr_raw_U_C1120":weighted_corr(sample.u_it,sample.c1120,sample.wgt)
    }
    # Rank/conditioning of the two-way-FE-transformed regressor matrix.
    transformed={}
    for v in ["c6120","c3010","c3110","income_q","age_2","age_3","age_4","c1120","u_it","mu_loo","d_loo"]:
        transformed[v]=residualize(v,[],sample).to_numpy(float)
    matrix=np.column_stack([transformed[v] for v in transformed])
    sw=np.sqrt(sample.wgt.to_numpy(float))
    centered=matrix-np.average(matrix,axis=0,weights=sample.wgt.to_numpy(float))
    norms=np.sqrt(np.average(centered**2,axis=0,weights=sample.wgt.to_numpy(float)))
    valid=norms>1e-12
    standardized=centered[:,valid]/norms[valid]
    weighted_matrix=standardized*sw[:,None]
    singular=np.linalg.svd(weighted_matrix,compute_uv=False)
    tol=(singular.max()*max(weighted_matrix.shape)*np.finfo(float).eps) if len(singular) else 0.0
    rank=int((singular>tol).sum())
    conditioning={
      "regressors":int(standardized.shape[1]),"numerical_rank":rank,
      "full_column_rank":bool(rank==standardized.shape[1]),
      "condition_number":float(singular.max()/singular.min()) if len(singular) and singular.min()>0 else None,
      "smallest_singular_value":float(singular.min()) if len(singular) else None,
      "method":"weighted SVD of individually two-way-FE-residualized and standardized regressors; diagnostic approximation to transformed design conditioning"
    }

    # Remaining identifying variation in D after respondent and wave effects.
    rd=residualize("d_loo",[],sample)
    partial["residual_sd_D_after_respondent_FE_wave_FE"]=float(rd.std())
    partial["weighted_sd_D_after_respondent_FE_wave_FE"]=float(np.sqrt(
      np.average((rd-np.average(rd,weights=sample.wgt))**2,weights=sample.wgt)))

    # Cell-level clustering sensitivity: respondent × quintile-wave cell.
    raw=sample.reset_index()
    raw["cell_id"]=raw.wave.astype(str)+"_"+raw.income_q.astype(str)
    clusters=pd.DataFrame({
      "respondent_cluster":pd.Categorical(raw.a0010).codes,
      "quintile_wave_cell_cluster":pd.Categorical(raw.cell_id).codes
    },index=sample.index)
    try:
        fit_cell=fit_model(sample,specs["M3"],clusters=clusters)
        cell_cluster={
          "status":"estimated","cluster_count_respondent":int(raw.a0010.nunique()),
          "cluster_count_quintile_wave":int(raw.cell_id.nunique()),
          "se":{k:float(v) for k,v in fit_cell.std_errors.items()},
          "p":{k:float(v) for k,v in fit_cell.pvalues.items()},
          "covariance":"two-way clustered by respondent and income-quintile × wave cell"}
    except Exception as exc:
        cell_cluster={"status":"not_available","reason":f"{type(exc).__name__}: {exc}",
          "warning":"Do not interpret respondent-only inference as cell-level robust inference."}

    result={
      "status":"completed_exploratory_diagnostics",
      "protocol_status":"frozen_confirmatory_specification_unchanged",
      "sample":{"nobs":int(len(sample)),"respondents":int(raw.a0010.nunique()),
        "waves":sorted(map(int,raw.wave.unique())),"effective_n_rule":"n_eff >= 100",
        "same_complete_case_sample_for_all_M0_M3":True},
      "same_sample_models":models,"incremental_tests":incremental,
      "within_person_support":support,"cell_support":cell_count,
      "U_vs_point_expectation":partial,"transformed_design_conditioning":conditioning,"cell_level_inference":cell_cluster,
      "interpretation":"Exploratory conditional-identification diagnostics, not causal estimates. Aggregate statistics only; no respondent-level records exported."
    }
    out.write_text(json.dumps(result,indent=2,ensure_ascii=False),encoding="utf-8")
    print(json.dumps({"status":result["status"],"output":str(out.relative_to(ROOT)),
      "nobs":result["sample"]["nobs"],"respondents":result["sample"]["respondents"],
      "models":list(models),"cell_cluster_status":cell_cluster["status"]},indent=2))
if __name__=="__main__": main()
