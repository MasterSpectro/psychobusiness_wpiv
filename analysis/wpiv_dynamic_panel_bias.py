#!/usr/bin/env python3
"""No-lag FE and Arellano–Bond difference-GMM sensitivity for WPIV M3."""
from __future__ import annotations
import argparse, io, json, re, sys
from contextlib import redirect_stdout
from pathlib import Path
import numpy as np
import pandas as pd
if int(np.__version__.split(".")[0]) >= 2:
    raise RuntimeError(f"pydynpd compatibility requires NumPy 1.x; found {np.__version__}")
from linearmodels.panel import PanelOLS

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from scripts.run_wpiv import load_data, construct_features, add_group_stats, make_panel, yml

NEEDED=["c6120_next","c6120","c1120","u_it","mu_loo","d_loo",
        "c3010","c3110","income_q","age_2","age_3","age_4","wgt"]
BASE=["c3010","c3110","income_q","age_2","age_3","age_4"]
M3_TERMS=BASE+["c1120","u_it","mu_loo","d_loo"]

def fit_fe(x, terms, weighted, two_way=False):
    formula="c6120_next ~ 1 + "+" + ".join(terms)+" + EntityEffects + TimeEffects"
    fit=PanelOLS.from_formula(formula,data=x,weights=(x.wgt if weighted else None),
        drop_absorbed=True,check_rank=False).fit(
        cov_type="clustered",cluster_entity=True,cluster_time=two_way)
    return {
        "status":"estimated","nobs":int(fit.nobs),
        "respondents":int(x.index.get_level_values(0).nunique()),
        "waves":int(x.index.get_level_values(1).nunique()),
        "within_r2":float(fit.rsquared_within),
        "coefficients":{
            k:{"estimate":float(fit.params[k]),"std_error":float(fit.std_errors[k]),
               "p_value":float(fit.pvalues[k])}
            for k in fit.params.index
        },
        "covariance":"respondent-and-wave two-way clustered" if two_way else "respondent-clustered",
        "weights":"WGT" if weighted else "unweighted"
    }

def parse_summary(summary):
    out={}
    patterns={
        "nobs":r"Number of obs\s*=\s*(\d+)",
        "groups":r"Number of groups\s*=\s*(\d+)",
        "instruments":r"Number of instruments\s*=\s*(\d+)",
        "hansen_p":r"Hansen test of overid\. restrictions:.*?Prob > Chi2\s*=\s*([0-9.eE+-]+)",
        "ar1_p":r"Arellano-Bond test for AR\(1\).*?Pr > z\s*=\s*([0-9.eE+-]+)",
        "ar2_p":r"Arellano-Bond test for AR\(2\).*?Pr > z\s*=\s*([0-9.eE+-]+)",
    }
    for key,pat in patterns.items():
        m=re.search(pat,summary,re.S)
        if m:
            val=m.group(1)
            out[key]=int(val) if key in {"nobs","groups","instruments"} else float(val)
    return out

def run_gmm(df, lag_window, two_lag=False):
    from pydynpd import regression
    a,b=lag_window
    vars_gmm=["c6120_next","c1120","u_it","mu_loo","d_loo","c3010","c3110","income_q"]
    if two_lag:
        instruments=f"gmm(c6120_next, {a}:{b}) "+" ".join(
            f"gmm({v}, 2:3)" for v in vars_gmm[1:])
        command=("c6120_next L1.c6120_next L2.c6120_next c1120 u_it mu_loo d_loo "
                 "c3010 c3110 income_q | "+instruments+" | timedumm collapse nolevel")
    else:
        instruments=" ".join(f"gmm({v}, {a}:{b})" for v in vars_gmm)
        command=("c6120_next L1.c6120_next c1120 u_it mu_loo d_loo "
                 "c3010 c3110 income_q | "+instruments+" | timedumm collapse nolevel")
    buffer=io.StringIO()
    try:
        with redirect_stdout(buffer):
            result=regression.abond(command,df,["entity_id","wave"])
    except SystemExit as exc:
        raise RuntimeError("pydynpd rejected the command or panel structure: "+buffer.getvalue()) from exc
    summary=buffer.getvalue()
    if not getattr(result,"models",None):
        raise RuntimeError("pydynpd returned no model object. Summary: "+summary[-4000:])
    model=result.models[0]
    table=model.regression_table
    rows=table.replace({np.nan:None}).to_dict(orient="records")
    diagnostics=parse_summary(summary)
    if diagnostics.get("instruments") is not None and diagnostics.get("groups") is not None:
        diagnostics["instrument_to_group_ratio"]=diagnostics["instruments"]/diagnostics["groups"]
        diagnostics["instruments_below_groups"]=diagnostics["instruments"]<diagnostics["groups"]
    return {
        "status":"estimated","estimator":"Arellano-Bond two-step difference GMM",
        "command":command,"lag_window":[a,b],
        "coefficients":rows,"diagnostics":diagnostics,
        "printed_summary":summary,
        "model_attribute_names":list(vars(model).keys()),
        "inference":"Two-step robust standard errors with Windmeijer finite-sample correction (pydynpd).",
        "weighting":"Unweighted; pydynpd difference-GMM implementation does not use the CES WGT observation weights.",
        "instrument_strategy":"Collapsed GMM-style instruments, lag window specified above, time dummies, difference equation only (nolevel)."
    }

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--config",default="config/study.yml")
    ap.add_argument("--out",default="outputs/wpiv_dynamic_panel_bias.json")
    args=ap.parse_args()
    cfg=yml((ROOT/args.config).resolve())
    raw=(ROOT/cfg.get("raw_dir","data/raw")).resolve()
    out=(ROOT/args.out).resolve(); out.parent.mkdir(parents=True,exist_ok=True)

    data,_=load_data(raw)
    d=construct_features(data)
    d,_=add_group_stats(d)
    panel=make_panel(d)
    sample=panel.dropna(subset=NEEDED).copy()
    sample=sample.loc[sample.wgt>0].copy()
    if sample.empty: raise RuntimeError("No observations in the frozen M3 complete-case sample.")
    sample=sample.set_index(["a0010","wave"]).sort_index()
    if sample.index.duplicated().any(): raise RuntimeError("Duplicate entity-wave keys in M3 sample.")

    # Confirm that L1(c6120_next) is the same observed regressor as C6120_t.
    z=sample.reset_index().sort_values(["a0010","wave"]).copy()
    by=z.groupby("a0010",sort=False)
    z["lag_y"]=by.c6120_next.shift(1)
    z["lag_wave"]=by.wave.shift(1)
    aligned=z.loc[z.lag_wave.eq(z.wave-1)]
    alignment={
        "consecutive_pairs":int(len(aligned)),
        "share_lagged_outcome_equal_C6120_t":float(
            np.isclose(aligned.lag_y,aligned.c6120,equal_nan=False).mean()) if len(aligned) else None
    }

    weighted_dynamic=fit_fe(sample,["c6120"]+M3_TERMS,True)
    weighted_no_lag=fit_fe(sample,M3_TERMS,True)
    unweighted_dynamic=fit_fe(sample,["c6120"]+M3_TERMS,False)
    unweighted_no_lag=fit_fe(sample,M3_TERMS,False)
    two_way_no_lag=fit_fe(sample,M3_TERMS,True,two_way=True)

    gmm_data=sample.reset_index().copy()
    gmm_data["entity_id"]=pd.Categorical(gmm_data.a0010.astype(str)).codes.astype(int)
    gmm_data=gmm_data[["entity_id","wave","c6120_next","c1120","u_it","mu_loo","d_loo",
                       "c3010","c3110","income_q"]].copy()
    gmm_results={}
    for name,window in [("primary_lags_2_3",(2,3)),("sensitivity_lags_2_4",(2,4)),("deeper_lags_3_5",(3,5)),("deeper_lags_3_6",(3,6))]:
        try:
            gmm_results[name]=run_gmm(gmm_data,window)
        except Exception as exc:
            gmm_results[name]={"status":"failed","error":f"{type(exc).__name__}: {exc}"}
    try:
        gmm_results["two_lag_outcome_lags_3_5"]=run_gmm(gmm_data,(3,5),two_lag=True)
    except Exception as exc:
        gmm_results["two_lag_outcome_lags_3_5"]={"status":"failed","error":f"{type(exc).__name__}: {exc}"}

    result={
        "status":"completed_dynamic_panel_bias_sensitivity",
        "runtime":{"numpy_version":np.__version__,"pandas_version":pd.__version__},
        "protocol_status":"Exploratory sensitivity; the frozen WPIV M0-M3 specification is not changed.",
        "sample":{
            "nobs":int(len(sample)),
            "respondents":int(sample.index.get_level_values(0).nunique()),
            "waves":sorted(map(int,sample.index.get_level_values(1).unique())),
            "effective_n_rule":"same complete-case M3 sample, n_eff >= 100 for mu_loo and d_loo",
            "same_sample_for_dynamic_and_no_lag_FE":True
        },
        "lag_alignment_check":alignment,
        "fixed_effects":{
            "dynamic_M3_WGT":weighted_dynamic,
            "no_lag_M3_WGT":weighted_no_lag,
            "dynamic_M3_unweighted":unweighted_dynamic,
            "no_lag_M3_unweighted":unweighted_no_lag,
            "no_lag_M3_WGT_two_way_cluster":two_way_no_lag
        },
        "difference_GMM":gmm_results,
        "interpretation":"The no-lag FE model assesses sensitivity to omitting C6120_t. Difference GMM removes respondent effects by first differencing and instruments the lagged dependent variable with deeper lags; validity depends on moment restrictions, no second-order serial correlation in differenced errors, and acceptable overidentification diagnostics. It is an alternative dynamic-panel estimator, not a causal identification design.",
        "privacy":"Aggregate model outputs only; no respondent identifiers or row-level observations are exported."
    }
    out.write_text(json.dumps(result,indent=2,ensure_ascii=False),encoding="utf-8")
    print(json.dumps({"status":result["status"],"nobs":result["sample"]["nobs"],
        "respondents":result["sample"]["respondents"],
        "gmm_status":{k:v.get("status") for k,v in gmm_results.items()},
        "output":str(out.relative_to(ROOT))},indent=2))

if __name__=="__main__":
    main()


# Reproducibility note: this analysis is exploratory unless its protocol and
# external validation criteria have been independently registered and reviewed.
