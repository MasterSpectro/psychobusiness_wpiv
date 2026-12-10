#!/usr/bin/env python3
"""WPIV CES pipeline v0.2: audit, six-bin entropy, leave-one-out disagreement,
panel models M0-M3, temporal holdout, and aggregate-only reports.
Robustness includes respondent-specific leave-one-out weighted IQR/MAD
alternatives, with low-effective-support group cells excluded by the frozen gate.
"""
from __future__ import annotations
import argparse, hashlib, json, math, platform, sys
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import chi2
import yaml
from linearmodels.panel import PanelOLS

ROOT=Path(__file__).resolve().parents[1]
C1150=[f"c1150_{i}" for i in range(1,9)]
C1152=[f"c1152_{i}" for i in range(1,11)]
BASE=["a0010","a0020","a0030","wgt","c1120","c6120","c6020","c3010","c3110",
      "b7040_quintile","a1010_age_prec"]
OPTIONAL=["emp_status","c6020"]
TOL=1.0
SPECIAL_PROB={"-1","-2","-3","-8","-9",""}
MIN_GROUP_ESS=100

def digest(p):
    h=hashlib.sha256()
    with p.open("rb") as f:
        for b in iter(lambda:f.read(1024*1024),b""): h.update(b)
    return h.hexdigest()

def yml(p):
    with p.open(encoding="utf-8") as f: return yaml.safe_load(f) or {}

def num(s):
    return pd.to_numeric(s,errors="coerce")

def entropy(p):
    p=np.asarray(p,dtype=float)
    z=np.zeros_like(p)
    m=p>0
    z[m]=p[m]*np.log(p[m])
    return -z.sum(axis=1)/math.log(p.shape[1])

def six_bins(df,wave):
    """Harmonize both CES instruments to six common probability intervals."""
    n=len(df); out=np.full((n,6),np.nan)
    waves=wave.to_numpy(dtype=int)
    old=waves<=30
    new=~old
    if old.any():
        x=df.loc[old,C1150].to_numpy(dtype=float)/100
        out[old]=np.column_stack([x[:,6]+x[:,7],x[:,5],x[:,4],x[:,3],x[:,2],x[:,0]+x[:,1]])
    if new.any():
        x=df.loc[new,C1152].to_numpy(dtype=float)/100
        out[new]=np.column_stack([x[:,7]+x[:,8]+x[:,9],x[:,6],x[:,5],x[:,4],x[:,3],x[:,0]+x[:,1]+x[:,2]])
    return out

def wave_month(wave):
    return str(pd.Period("2020-04",freq="M")+(int(wave)-4))

def loo_weighted_quantiles(values,weights,quantiles):
    """Leave-one-out weighted inverse-ECDF quantiles (one excluded row per result)."""
    x=np.asarray(values,dtype=float); w=np.asarray(weights,dtype=float)
    if x.ndim!=1 or w.ndim!=1 or len(x)!=len(w) or len(x)<2:
        raise ValueError("LOO quantiles require equal one-dimensional arrays with n >= 2.")
    if not np.isfinite(x).all() or not np.isfinite(w).all() or (w<=0).any():
        raise ValueError("LOO quantiles require finite values and strictly positive weights.")
    order=np.argsort(x,kind="mergesort")
    xs=x[order]; ws=w[order]; cum=np.cumsum(ws); total=float(cum[-1])
    original_to_sorted=np.empty(len(x),dtype=int); original_to_sorted[order]=np.arange(len(x))
    out=np.empty((len(x),len(quantiles)),dtype=float)
    for k,q in enumerate(quantiles):
        if not 0<q<1: raise ValueError("Quantiles must lie strictly between zero and one.")
        target=q*(total-ws)
        j=np.fromiter((np.searchsorted(cum,t,side="left") for t in target),dtype=int,count=len(x))
        adjust=j>=original_to_sorted
        if adjust.any():
            idx=np.flatnonzero(adjust)
            j[adjust]=np.fromiter((np.searchsorted(cum,target[i]+ws[i],side="left")
                                   for i in idx),dtype=int,count=len(idx))
        out[:,k]=xs[np.clip(j,0,len(x)-1)]
    return out

def weighted_quantile(x,w,q):
    order=np.argsort(x); x=np.asarray(x)[order]; w=np.asarray(w)[order]
    c=np.cumsum(w)-0.5*w
    if w.sum()<=0: return np.nan
    return float(np.interp(q*w.sum(),c,x,left=x[0],right=x[-1]))

def load_data(raw):
    files=sorted(raw.glob("ecb.CES_data_*_monthly.en.csv"))
    if not files: raise FileNotFoundError("No CES monthly CSV files found.")
    frames=[]; audits=[]
    for path in files:
        header=pd.read_csv(path,nrows=0).columns.str.lower().tolist()
        missing=[c for c in BASE if c not in header]
        has_old=set(C1150).issubset(header); has_new=set(C1152).issubset(header)
        if not (has_old or has_new): missing.append("complete_C1150_or_C1152_block")
        item={"file":str(path.relative_to(ROOT)),"sha256":digest(path),
              "bytes":path.stat().st_size,"missing_columns":missing}
        if missing:
            item["status"]="blocked_missing_columns"; audits.append(item); continue
        keep=BASE+[c for c in C1150+C1152+OPTIONAL if c in header]
        chunks=[]; scanned=fr_count=0
        for ch in pd.read_csv(path,usecols=keep,chunksize=100000,dtype=str,
                              encoding="utf-8-sig",low_memory=False):
            scanned+=len(ch)
            fr=ch.loc[ch.a0020.astype(str).str.upper().str.strip().eq("FR")].copy()
            fr_count+=len(fr)
            if not fr.empty: chunks.append(fr)
        item.update({"rows_scanned":scanned,"france_rows":fr_count,"status":"audited"})
        audits.append(item)
        if chunks: frames.append(pd.concat(chunks,ignore_index=True))
    if not frames: raise RuntimeError("No French CES records could be loaded.")
    data=pd.concat(frames,ignore_index=True)
    for c in C1150+C1152+OPTIONAL:
        if c not in data.columns: data[c]=np.nan
    data["a0030"]=num(data.a0030)
    data=data.loc[data.a0030.notna()].copy()
    data["wave"]=data.a0030.astype(int)
    data["a0010"]=data.a0010.astype(str)
    keys=["a0010","wave"]
    dup=data.duplicated(keys,keep=False)
    duplicate_count=int(dup.sum())
    if duplicate_count:
        examples=data.loc[dup,keys].head(10).to_dict("records")
        raise RuntimeError(f"Duplicate respondent-wave keys ({duplicate_count}); examples={examples}")
    # Link the official CES background module by respondent ID and country only.
    bg_path=raw/"ecb.CES_data_background.en.csv"
    bg_vars=["a1020_prec","b1000_prec","b2100_prec","b4050","b4100"]
    if bg_path.exists():
        bh=pd.read_csv(bg_path,nrows=0).columns.str.lower().tolist()
        bkeep=["a0010","a0020"]+[c for c in bg_vars if c in bh]
        if not {"a0010","a0020"}.issubset(bh):
            raise RuntimeError("Background module lacks A0010/A0020 linking keys.")
        bg=pd.read_csv(bg_path,usecols=bkeep,dtype=str,encoding="utf-8-sig")
        bg["a0010"]=bg.a0010.astype(str)
        bg["a0020"]=bg.a0020.astype(str).str.upper().str.strip()
        bg=bg.loc[bg.a0020.eq("FR")].copy()
        if bg.duplicated(["a0010","a0020"]).any():
            raise RuntimeError("Duplicate French respondent keys in CES background module.")
        bg_rows=len(bg)
        data=data.merge(bg,on=["a0010","a0020"],how="left",validate="many_to_one")
        for c in bg_vars:
            if c not in data.columns: data[c]=np.nan
        audits.append({"file":str(bg_path.relative_to(ROOT)),"sha256":digest(bg_path),
          "bytes":bg_path.stat().st_size,"status":"audited_background_module",
          "french_background_respondents":int(bg_rows),
          "monthly_rows_matched":int(data.a1020_prec.notna().sum()),
          "match_rate":float(data.a1020_prec.notna().mean())})
    else:
        for c in bg_vars: data[c]=np.nan
        audits.append({"file":str(bg_path),"status":"not_available_background_module"})
    return data,audits

def construct_features(data):
    d=data.copy()
    # Convert numeric survey fields; special codes are filtered by valid ranges below.
    numeric=BASE[3:]+C1150+C1152+OPTIONAL+["a1020_prec","b1000_prec","b2100_prec","b4050","b4100"]
    for c in numeric: d[c]=num(d[c])
    # Instrument selection is fixed by CES questionnaire history.
    old=d.wave<=30
    old_ok=old.to_numpy()
    valid=np.zeros(len(d),dtype=bool)
    if old_ok.any():
        a=d.loc[old,C1150].to_numpy(dtype=float)
        valid[old_ok]=np.isfinite(a).all(axis=1) & (a>=0).all(axis=1) & (a<=100).all(axis=1) & (np.abs(a.sum(axis=1)-100)<=TOL)
    if (~old).any():
        a=d.loc[~old,C1152].to_numpy(dtype=float)
        valid[~old_ok]=np.isfinite(a).all(axis=1) & (a>=0).all(axis=1) & (a<=100).all(axis=1) & (np.abs(a.sum(axis=1)-100)<=TOL)
    q=six_bins(d,d.wave)
    valid &= np.isfinite(q).all(axis=1)
    valid &= (q>=0).all(axis=1) & (q<=1).all(axis=1)
    valid &= np.abs(q.sum(axis=1)-1)<=TOL/100
    q[valid]=q[valid]/q[valid].sum(axis=1,keepdims=True)
    d["u_it"]=np.nan
    d.loc[valid,"u_it"]=entropy(q[valid])
    d["c1120"]=num(d.c1120)
    d["c6120"]=num(d.c6120)
    d["c6020"]=num(d.c6020)
    d["wgt"]=num(d.wgt)
    d["c3010"]=num(d.c3010); d["c3110"]=num(d.c3110)
    # A1010_AGE_PREC is categorical (1=18-34, 2=35-49, 3=50-70, 4=71+), not exact age.
    d["age_group"]=num(d.a1010_age_prec)
    d.loc[~d.age_group.isin([1,2,3,4]),"age_group"]=np.nan
    for k in (2,3,4): d[f"age_{k}"]=np.where(d.age_group.notna(),(d.age_group==k).astype(float),np.nan)
    d["income_q"]=num(d.b7040_quintile)
    d.loc[~d.income_q.between(1,5),"income_q"]=np.nan
    d["emp_status"]=num(d.emp_status)
    d["gender"]=num(d.a1020_prec)
    d.loc[~d.gender.isin([1,2]),"gender"]=np.nan
    d["household_size"]=num(d.b1000_prec)
    d.loc[~d.household_size.between(1,5),"household_size"]=np.nan
    d["education"]=num(d.b2100_prec)
    d.loc[~d.education.isin([1,2,3]),"education"]=np.nan
    d["risk_attitude"]=num(d.b4050)
    d.loc[~d.risk_attitude.between(1,7),"risk_attitude"]=np.nan
    d["trust"]=num(d.b4100)
    d.loc[~d.trust.between(0,10),"trust"]=np.nan
    # CES C1120 and C6120 valid ranges; sentinel values outside the range are excluded.
    d.loc[~d.c1120.between(-100,100),"c1120"]=np.nan
    d.loc[~d.c6120.between(-100,100),"c6120"]=np.nan
    d.loc[~d.c6020.between(-100,100),"c6020"]=np.nan
    d.loc[~d.wgt.gt(0),"wgt"]=np.nan
    d["prob_valid"]=valid
    d["instrument"]=np.where(d.wave<=30,"C1150","C1152")
    return d

def add_group_stats(d):
    # Group = France x wave x household income quintile, as pre-specified.
    z=d.loc[d.c1120.notna() & d.wgt.notna() & d.income_q.between(1,5)].copy()
    z["wx"]=z.wgt*z.c1120; z["wx2"]=z.wgt*z.c1120**2
    g=z.groupby(["wave","income_q"],observed=True).agg(
        sw=("wgt","sum"),sw2=("wgt",lambda x:float(np.square(x).sum())),
        swx=("wx","sum"),swx2=("wx2","sum"),n=("a0010","size")).reset_index()
    g["mu_g"]=g.swx/g.sw
    g["var_g"]=(g.swx2/g.sw)-g.mu_g**2
    g["d_g"]=np.sqrt(g.var_g.clip(lower=0))
    g["n_eff"]=g.sw**2/g.sw2
    # Robust weighted IQR and MAD by group cell.
    qrows=[]
    for (wave,q),cell in z.groupby(["wave","income_q"],observed=True):
        x=cell.c1120.to_numpy(float); w=cell.wgt.to_numpy(float)
        med=weighted_quantile(x,w,.5)
        qrows.append({"wave":wave,"income_q":q,"iqr_g":weighted_quantile(x,w,.75)-weighted_quantile(x,w,.25),
                      "mad_g":weighted_quantile(np.abs(x-med),w,.5)})
    g=g.merge(pd.DataFrame(qrows),on=["wave","income_q"],how="left")
    # Leave-one-out group statistics; individual i is removed from its own group cell.
    d=d.merge(g,on=["wave","income_q"],how="left",validate="many_to_one")
    denom=d.sw-d.wgt
    loo_mu=(d.swx-d.wgt*d.c1120)/denom
    loo_second=(d.swx2-d.wgt*d.c1120**2)/denom
    d["mu_loo"]=loo_mu
    d["d_loo"]=np.sqrt((loo_second-loo_mu**2).clip(lower=0))
    # Robust alternatives remove respondent i from the weighted empirical CDF.
    # MAD uses the full-cell weighted median as a common center, but excludes i
    # from the weighted distribution of absolute deviations.
    robust_rows=[]
    for (wave,q),cell in z.groupby(["wave","income_q"],observed=True):
        xv=cell.c1120.to_numpy(float); wv=cell.wgt.to_numpy(float)
        med=weighted_quantile(xv,wv,.5)
        iqr=loo_weighted_quantiles(xv,wv,[.25,.75])
        mad=loo_weighted_quantiles(np.abs(xv-med),wv,[.5])[:,0]
        robust_rows.append(pd.DataFrame({"_row":cell.index.to_numpy(),
            "iqr_loo":iqr[:,1]-iqr[:,0],"mad_loo":mad}))
    robust=pd.concat(robust_rows,ignore_index=True).set_index("_row")
    d["iqr_loo"]=robust.reindex(d.index).iqr_loo.to_numpy()
    d["mad_loo"]=robust.reindex(d.index).mad_loo.to_numpy()
    # Confirmatory group cells below effective-N threshold are not used.
    d.loc[d.n_eff<MIN_GROUP_ESS,["mu_loo","d_loo","iqr_loo","mad_loo"]]=np.nan
    return d,g

def make_panel(d):
    d=d.sort_values(["a0010","wave"]).copy()
    d["next_wave"]=d.groupby("a0010").wave.shift(-1)
    d["c6120_next"]=d.groupby("a0010").c6120.shift(-1)
    d["c6020_t12_wave"]=d.groupby("a0010").wave.shift(-12)
    d["c6020_t12"]=d.groupby("a0010").c6020.shift(-12)
    d=d.loc[d.next_wave.eq(d.wave+1)].copy()
    # EMP_STATUS begins at wave 32; excluded from the full-period main control set.
    # Available pre-specified economic controls in the monthly file: C3010/C3110,
    # income quintile and age. Time-invariant/undocumented controls are not guessed.
    d["wave_trend"]=d.wave.astype(float)
    month_num=((d.wave-4+3)%12)+1
    d["month_sin"]=np.sin(2*np.pi*(month_num-1)/12)
    d["month_cos"]=np.cos(2*np.pi*(month_num-1)/12)
    return d

def _estimate_set(x,formulas,weighting=True):
    from linearmodels.panel import PanelOLS
    models={}; result={}
    for name,preds in formulas.items():
        formula="c6120_next ~ 1 + "+" + ".join(preds)+" + EntityEffects + TimeEffects"
        mod=PanelOLS.from_formula(formula,data=x,weights=(x.wgt if weighting else None),
                                  drop_absorbed=True,check_rank=False)
        res=mod.fit(cov_type="clustered",cluster_entity=True)
        models[name]=res
        result[name]={"nobs":int(res.nobs),"rsquared_within":float(res.rsquared_within),
          "rsquared_overall":float(res.rsquared_overall),
          "params":{k:float(v) for k,v in res.params.items()},
          "std_errors":{k:float(v) for k,v in res.std_errors.items()},
          "pvalues":{k:float(v) for k,v in res.pvalues.items()},
          "covariance":"respondent-clustered","WGT_weighted_least_squares":bool(weighting)}
    return result,models

def fit_models(panel,outdir,weighting=True,robust=False):
    individual_cols=["c6120_next","c6120","c1120","u_it","c3010","c3110",
                     "income_q","age_2","age_3","age_4","wgt"]
    x0=panel.dropna(subset=individual_cols).copy()
    x0=x0.loc[x0.wgt>0]
    if x0.empty:
        raise RuntimeError("No complete respondent-wave observations for individual models M0-M2.")
    x0=x0.set_index(["a0010","wave"]).sort_index()
    base=["c6120","c3010","c3110","income_q","age_2","age_3","age_4"]
    formulas_ind={"M0":base,"M1":base+["c1120"],"M2":base+["c1120","u_it"]}
    individual,individual_models=_estimate_set(x0,formulas_ind,weighting)

    # H2 requires valid leave-one-out quintile-wave statistics and n_eff >= 100.
    xg=panel.dropna(subset=individual_cols+["mu_loo","d_loo"]).copy()
    xg=xg.loc[xg.wgt>0]
    group_results=None; group_models={}
    formulas_group={"M0":base,"M1":base+["c1120"],"M2":base+["c1120","u_it"],
                    "M3":base+["c1120","u_it","mu_loo","d_loo"]}
    if not xg.empty:
        xg=xg.set_index(["a0010","wave"]).sort_index()
        group_results,group_models=_estimate_set(xg,formulas_group,weighting)
    else:
        group_results={"status":"blocked","reason":"No respondent-wave observations remain in quintile-wave cells with effective N >= 100."}

    results={"individual_sample":individual,"group_sample":group_results}
    results["hypothesis_tests"]={
      "H1_U_incremental":{"sample":"individual_complete_case",
        "coefficient":individual["M2"]["params"].get("u_it"),
        "p_value":individual["M2"]["pvalues"].get("u_it"),
        "interpretation":"U_it adds information conditional on C1120_it, C6120_it and controls."}}
    if group_models:
        results["hypothesis_tests"]["H2_D_incremental"]={
          "sample":"quintile_wave_cells_effective_N_at_least_100",
          "coefficient":group_results["M3"]["params"].get("d_loo"),
          "p_value":group_results["M3"]["pvalues"].get("d_loo"),
          "conditional_on":["leave_one_out_group_mean_C1120","U_it","C1120_it","C6120_it","controls","individual_FE","wave_FE"]}
        try:
            terms=["u_it","d_loo"]
            beta=group_models["M3"].params.loc[terms].to_numpy(dtype=float)
            cov=group_models["M3"].cov.loc[terms,terms].to_numpy(dtype=float)
            statistic=float(beta.T @ np.linalg.solve(cov,beta))
            results["joint_H1_H2"]={"statistic":statistic,"p_value":float(chi2.sf(statistic,df=2)),
              "df":2,"sample":"group_complete_case","reference_distribution":"chi-square asymptotic Wald test",
              "interpretation":"joint null that U_it and D_g_t add no conditional information"}
        except Exception as exc:
            results["joint_H1_H2"]={"status":"not_available","reason":str(exc)}
    else:
        results["hypothesis_tests"]["H2_D_incremental"]={"status":"blocked",
          "reason":"No eligible group-wave cells with effective N >= 100."}
        results["joint_H1_H2"]={"status":"blocked","reason":"M3 cannot be estimated."}
    # Robustness: replace weighted-SD disagreement with respondent-specific
    # leave-one-out weighted IQR and MAD, one alternative at a time.
    robust_alternatives={}
    for alt,label in [("iqr_loo","M3_IQR_LOO"),("mad_loo","M3_MAD_LOO")]:
        required_alt=individual_cols+["mu_loo",alt]
        xa=panel.dropna(subset=required_alt).copy()
        xa=xa.loc[xa.wgt>0].set_index(["a0010","wave"]).sort_index()
        if xa.empty:
            robust_alternatives[label]={"status":"blocked","reason":"No complete cases for alternative dispersion regressor."}
            continue
        pred=base+["c1120","u_it","mu_loo",alt]
        formula_alt={"M3":pred}
        weighted_res,weighted_mod=_estimate_set(xa,formula_alt,True)
        unweighted_res,unweighted_mod=_estimate_set(xa,formula_alt,False)
        key=alt
        robust_alternatives[label]={
          "status":"estimated","regressor":alt,"nobs":weighted_res["M3"]["nobs"],
          "unique_respondents":int(xa.index.get_level_values(0).nunique()),
          "weighted":weighted_res["M3"],"unweighted":unweighted_res["M3"],
          "interpretation":"Alternative dispersion proxy; coefficient is conditional on C1120, U_it, leave-one-out group mean and fixed effects."}
    (outdir/"robust_alternative_models.json").write_text(
        json.dumps(robust_alternatives,indent=2,ensure_ascii=False),encoding="utf-8")
    results["robust_alternative_models"]={k:({"status":v.get("status"),"regressor":v.get("regressor"),
        "nobs":v.get("nobs"),"weighted_p_value":v.get("weighted",{}).get("pvalues",{}).get(v.get("regressor")),
        "unweighted_p_value":v.get("unweighted",{}).get("pvalues",{}).get(v.get("regressor")),
        "weighted_coefficient":v.get("weighted",{}).get("params",{}).get(v.get("regressor"))} if v.get("status")=="estimated" else v)
        for k,v in robust_alternatives.items()}
    (outdir/"panel_models.json").write_text(json.dumps(results,indent=2,ensure_ascii=False),encoding="utf-8")

    # Two-way cluster sensitivity on the H2/M3 group sample.
    if group_models:
        try:
            sens={}
            for name,preds in formulas_group.items():
                formula="c6120_next ~ 1 + "+" + ".join(preds)+" + EntityEffects + TimeEffects"
                res=PanelOLS.from_formula(formula,data=xg,weights=(xg.wgt if weighting else None),
                    drop_absorbed=True,check_rank=False).fit(cov_type="clustered",cluster_entity=True,cluster_time=True)
                sens[name]={"nobs":int(res.nobs),"params":{k:float(v) for k,v in res.params.items()},"std_errors":{k:float(v) for k,v in res.std_errors.items()},"tstats":{k:float(v) for k,v in res.tstats.items()},"pvalues":{k:float(v) for k,v in res.pvalues.items()},"df_resid":int(res.df_resid),"covariance":"respondent-and-wave two-way clustered","WGT_weighted_least_squares":bool(weighting)}
            (outdir/"two_way_cluster_sensitivity.json").write_text(json.dumps(sens,indent=2),encoding="utf-8")
        except Exception as e:
            (outdir/"two_way_cluster_sensitivity.json").write_text(json.dumps({"status":"not_available","reason":str(e)},indent=2),encoding="utf-8")
    else:
        (outdir/"two_way_cluster_sensitivity.json").write_text(json.dumps({"status":"blocked","reason":"No eligible M3 group sample."},indent=2),encoding="utf-8")

    if weighting:
        unweighted={"individual_sample":_estimate_set(x0,formulas_ind,False)[0]}
        if not xg.empty: unweighted["group_sample"]=_estimate_set(xg,formulas_group,False)[0]
        (outdir/"unweighted_sensitivity.json").write_text(json.dumps(unweighted,indent=2),encoding="utf-8")
    return (xg if not xg.empty else x0),results

def temporal_holdout(panel,outdir):
    # Last 12 waves are untouched. Forecast specification uses entity effects plus
    # deterministic trend/seasonality (future wave fixed effects are not estimable).
    from linearmodels.panel import PanelOLS
    waves=sorted(panel.wave.unique())
    if len(waves)<=12:
        return {"status":"exploratory_only","reason":"12-wave holdout leaves insufficient training waves."}
    cutoff=waves[-12]
    required=["c6120_next","c6120","c1120","u_it","mu_loo","d_loo","c3010","c3110","income_q","age_2","age_3","age_4","wgt"]
    z=panel.dropna(subset=required).copy()
    z=z.loc[z.wgt>0]
    train=z.loc[z.wave<cutoff].copy()
    test=z.loc[z.wave>=cutoff].copy()
    preds={"M0":["c6120","c3010","c3110","income_q","age_2","age_3","age_4"],
           "M1":["c6120","c3010","c3110","income_q","age_2","age_3","age_4","c1120"],
           "M2":["c6120","c3010","c3110","income_q","age_2","age_3","age_4","c1120","u_it"],
           "M3":["c6120","c3010","c3110","income_q","age_2","age_3","age_4","c1120","u_it","mu_loo","d_loo"]}
    out={}
    for name,terms in preds.items():
        formula="c6120_next ~ 1 + "+" + ".join(terms+["wave_trend","month_sin","month_cos"])+" + EntityEffects"
        tr=train.set_index(["a0010","wave"]).sort_index()
        te=test.set_index(["a0010","wave"]).sort_index()
        try:
            r=PanelOLS.from_formula(formula,data=tr,weights=tr.wgt,drop_absorbed=True,check_rank=False).fit(
                cov_type="clustered",cluster_entity=True)
            eff=r.estimated_effects.iloc[:,0].groupby(level=0).mean()
            common=te.index.get_level_values(0).isin(eff.index)
            te=te.loc[common]
            exog=pd.DataFrame({"Intercept":1.0},index=te.index)
            for term in terms+["wave_trend","month_sin","month_cos"]: exog[term]=te[term]
            co=r.params
            yhat=np.zeros(len(te),dtype=float)
            for term in exog.columns:
                if term=="Intercept":
                    if "Intercept" in co: yhat+=float(co["Intercept"])
                elif term in co: yhat+=exog[term].to_numpy()*float(co[term])
            entity=eff.reindex(te.index.get_level_values(0)).to_numpy()
            yhat+=entity
            actual=te.c6120_next.to_numpy(float)
            err=actual-yhat
            out[name]={"n_test":int(len(actual)),"cutoff_wave":int(cutoff),
              "mae":float(np.mean(np.abs(err))),"rmse":float(np.sqrt(np.mean(err**2))),
              "mean_signed_error":float(np.mean(err))}
        except Exception as e: out[name]={"status":"failed","reason":str(e)}
    (outdir/"temporal_holdout.json").write_text(json.dumps(out,indent=2),encoding="utf-8")
    return {"status":"completed","cutoff_wave":int(cutoff),"test_waves":waves[-12:],"models":out}

def secondary(panel,outdir):
    # C6020 at t+12 is a secondary retrospective self-report, never substituted for C6120.
    p=panel.copy()
    eligible=p.loc[p.c6020_t12_wave.eq(p.wave+12) & p.c6020_t12.notna()].copy()
    result={"C6020_t_plus_12":{"linked_observations":int(len(eligible)),
      "unique_respondents":int(eligible.a0010.nunique()),
      "interpretation":"retrospective household spending perception; not observed transactions"}}
    needed=["c6020_t12","c6120","c1120","u_it","mu_loo","d_loo","c3010","c3110",
            "income_q","age_2","age_3","age_4","wgt"]
    z=eligible.dropna(subset=needed).copy()
    z=z.loc[z.wgt>0]
    if len(z)>0:
        from linearmodels.panel import PanelOLS
        z=z.set_index(["a0010","wave"]).sort_index()
        base=["c6120","c3010","c3110","income_q","age_2","age_3","age_4"]
        specs={"M0":base,"M1":base+["c1120"],"M2":base+["c1120","u_it"],
               "M3":base+["c1120","u_it","mu_loo","d_loo"]}
        estimates={}
        for name,terms in specs.items():
            formula="c6020_t12 ~ 1 + "+" + ".join(terms)+" + EntityEffects + TimeEffects"
            fit=PanelOLS.from_formula(formula,data=z,weights=z.wgt,drop_absorbed=True,check_rank=False).fit(
                cov_type="clustered",cluster_entity=True)
            estimates[name]={"nobs":int(fit.nobs),
              "params":{k:float(v) for k,v in fit.params.items()},
              "std_errors":{k:float(v) for k,v in fit.std_errors.items()},
              "pvalues":{k:float(v) for k,v in fit.pvalues.items()}}
        result["C6020_t_plus_12"].update({"complete_case_n":int(len(z)),
          "unique_complete_case_respondents":int(z.index.get_level_values(0).nunique()),
          "models":estimates,"status":"secondary_panel_models_estimated"})
    else:
        result["C6020_t_plus_12"].update({"complete_case_n":int(len(z)),
          "status":"descriptive_only_no_complete_case_observations"})
    # EMP_STATUS is a four-category recode available from wave 32 (Aug 2022).
    emp=panel.loc[panel.wave.ge(32) & panel.emp_status.isin([1,2,3,4])].copy()
    emp_needed=["c6120_next","c6120","c1120","u_it","mu_loo","d_loo","c3010","c3110",
                "income_q","age_2","age_3","age_4","wgt","emp_status"]
    emp=emp.dropna(subset=emp_needed)
    emp=emp.loc[emp.wgt>0]
    emp_result={"status":"not_available","reason":"No complete post-wave-32 employment-status sample."}
    if not emp.empty:
        emp=emp.set_index(["a0010","wave"]).sort_index()
        base=["c6120","c3010","c3110","income_q","age_2","age_3","age_4"]
        specs={"M0":base,"M1":base+["c1120"],"M2":base+["c1120","u_it"],
               "M3":base+["c1120","u_it","mu_loo","d_loo"]}
        estimates={}
        for name,terms in specs.items():
            formula="c6120_next ~ 1 + "+" + ".join(terms)+" + C(emp_status) + EntityEffects + TimeEffects"
            fit=PanelOLS.from_formula(formula,data=emp,weights=emp.wgt,drop_absorbed=True,check_rank=False).fit(
                cov_type="clustered",cluster_entity=True)
            estimates[name]={"nobs":int(fit.nobs),
              "params":{k:float(v) for k,v in fit.params.items()},
              "std_errors":{k:float(v) for k,v in fit.std_errors.items()},
              "pvalues":{k:float(v) for k,v in fit.pvalues.items()}}
        emp_result={"status":"estimated","nobs":int(len(emp)),
          "unique_respondents":int(emp.index.get_level_values(0).nunique()),
          "models":estimates,"control":"EMP_STATUS categorical (1 employed, 2 unemployed, 3 retired, 4 other)"}
    result["post_wave_32_employment_status_sensitivity"]=emp_result

    # Exploratory respondent-level association with background risk and trust attitudes.
    from scipy.stats import spearmanr
    v=panel.copy()
    v["wu"]=v.wgt*v.u_it
    v["wu_den"]=np.where(v.u_it.notna(),v.wgt,0.0)
    v["wd"]=v.wgt*v.d_loo
    v["wd_den"]=np.where(v.d_loo.notna(),v.wgt,0.0)
    agg=v.groupby("a0010").agg(sum_wu=("wu","sum"),sum_wu_den=("wu_den","sum"),
        sum_wd=("wd","sum"),sum_wd_den=("wd_den","sum"),
        risk_attitude=("risk_attitude","first"),trust=("trust","first")).reset_index()
    agg["mean_u"]=agg.sum_wu/agg.sum_wu_den.replace(0,np.nan)
    agg["mean_d"]=agg.sum_wd/agg.sum_wd_den.replace(0,np.nan)
    correlations={}
    for xname in ["mean_u","mean_d"]:
        for yname in ["risk_attitude","trust"]:
            sub=agg[[xname,yname]].dropna()
            if len(sub)>2:
                rho,pval=spearmanr(sub[xname],sub[yname])
                correlations[f"{xname}_by_{yname}"]={"n_respondents":int(len(sub)),
                    "spearman_rho":float(rho),"p_value":float(pval)}
            else:
                correlations[f"{xname}_by_{yname}"]={"status":"not_available","n_respondents":int(len(sub))}
    result["background_risk_trust_exploratory"]={
      "status":"descriptive_association_only","risk_measure":"B4050 ordinal certainty-equivalent choice (1-7)",
      "trust_measure":"B4100 trust scale (0-10)","correlations":correlations,
      "warning":"Exploratory respondent-level Spearman correlations; not causal and not part of H1/H2."}
    (outdir/"secondary_analyses.json").write_text(json.dumps(result,indent=2),encoding="utf-8")
    return result


def quarterly_target_mask(frame, outcome):
    """Return the ECB-defined eligible sample for a three-month job probability."""
    if outcome == "q2302":
        return frame.emp_status_q.eq(2) & frame.q2302.between(0, 100)
    if outcome == "q2352":
        return frame.emp_status_q.eq(1) & frame.q2352.between(0, 100)
    raise ValueError(f"Unsupported quarterly employment outcome: {outcome}")


def quarterly_panel_diagnostics(sample, outcome):
    """Describe the repeated-measures support behind quarterly fixed-effects models."""
    if sample.empty:
        return {
            "respondents": 0, "respondents_with_2plus_waves": 0,
            "singleton_respondents": 0, "median_waves_per_respondent": None,
            "respondents_with_within_outcome_variation": 0,
            "respondents_with_within_U_variation": 0,
            "respondents_with_within_D_variation": 0
        }
    by_id = sample.groupby("a0010", observed=True)
    counts = by_id.size()
    def varying_respondents(variable):
        if variable not in sample.columns:
            return 0
        return int((by_id[variable].nunique(dropna=True) > 1).sum())
    return {
        "respondents": int(counts.size),
        "respondents_with_2plus_waves": int((counts >= 2).sum()),
        "singleton_respondents": int((counts == 1).sum()),
        "median_waves_per_respondent": float(counts.median()),
        "max_waves_per_respondent": int(counts.max()),
        "respondents_with_within_outcome_variation": varying_respondents(outcome),
        "respondents_with_within_U_variation": varying_respondents("u_it"),
        "respondents_with_within_D_variation": varying_respondents("d_loo")
    }


def run_quarterly_employment_analysis(monthly, outdir):
    """Estimate quarterly job-finding/job-loss expectations using official CES modules.

    Q2302 is observed for respondents classified unemployed (EMP_STATUS_Q=2);
    Q2352 is observed for respondents classified employed (EMP_STATUS_Q=1).
    Both outcomes refer to the next three months and are kept as separate samples.
    """
    raw = ROOT / "data" / "raw"
    files = sorted(raw.glob("ecb.CES_data_*_quarterly.en.csv"))
    audit = {"source_files": [], "status": "blocked", "reason": None}
    frames = []
    required = ["a0010", "a0020", "a0030", "wgt_q", "emp_status_q", "q2302", "q2352"]
    for path in files:
        header = pd.read_csv(path, nrows=0).columns.str.lower().tolist()
        missing = [c for c in required if c not in header]
        item = {"file": str(path.relative_to(ROOT)), "sha256": digest(path),
                "bytes": path.stat().st_size, "missing_columns": missing}
        if missing:
            item["status"] = "blocked_missing_columns"
            audit["source_files"].append(item)
            continue
        chunks = []
        rows = french = 0
        for ch in pd.read_csv(path, usecols=required + [
                c for c in ["a1010_age_prec_q", "b7040_quintile_q"] if c in header],
                chunksize=100000, dtype=str, encoding="utf-8-sig", low_memory=False):
            rows += len(ch)
            fr = ch.loc[ch.a0020.astype(str).str.upper().str.strip().eq("FR")].copy()
            french += len(fr)
            if not fr.empty:
                chunks.append(fr)
        item.update({"status": "audited", "rows_scanned": rows, "france_rows": french})
        audit["source_files"].append(item)
        if chunks:
            frames.append(pd.concat(chunks, ignore_index=True))
    if not frames:
        audit["reason"] = "No quarterly CES files with the required employment variables are available."
        (outdir / "quarterly_employment_analysis.json").write_text(
            json.dumps(audit, indent=2, ensure_ascii=False), encoding="utf-8")
        return audit

    q = pd.concat(frames, ignore_index=True)
    q["a0010"] = q.a0010.astype(str)
    q["a0020"] = q.a0020.astype(str).str.upper().str.strip()
    q["wave"] = num(q.a0030)
    q = q.loc[q.a0020.eq("FR") & q.wave.notna()].copy()
    q["wave"] = q.wave.astype(int)
    if q.duplicated(["a0010", "wave"]).any():
        dup = int(q.duplicated(["a0010", "wave"], keep=False).sum())
        raise RuntimeError(f"Duplicate quarterly respondent-wave keys: {dup}")
    for c in ["wgt_q", "emp_status_q", "q2302", "q2352",
              "a1010_age_prec_q", "b7040_quintile_q"]:
        if c not in q.columns:
            q[c] = np.nan
        q[c] = num(q[c])
    q.loc[~q.wgt_q.gt(0), "wgt_q"] = np.nan
    q.loc[~q.emp_status_q.isin([1, 2, 3, 4]), "emp_status_q"] = np.nan
    for c in ["q2302", "q2352"]:
        q.loc[~q[c].between(0, 100), c] = np.nan
    q["income_q_q"] = q.b7040_quintile_q
    q.loc[~q.income_q_q.between(1, 5), "income_q_q"] = np.nan
    q["age_group_q"] = q.a1010_age_prec_q
    q.loc[~q.age_group_q.isin([1, 2, 3, 4]), "age_group_q"] = np.nan
    for k in (2, 3, 4):
        q[f"age_{k}_q"] = np.where(q.age_group_q.notna(),
                                    (q.age_group_q == k).astype(float), np.nan)

    # Same respondent and CES wave only: no nearest-month or forward-fill matching.
    monthly_cols = ["a0010", "wave", "c1120", "u_it", "mu_loo", "d_loo",
                    "c3010", "c3110"]
    m = monthly[monthly_cols].copy()
    m["a0010"] = m.a0010.astype(str)
    m = m.drop_duplicates(["a0010", "wave"])
    linked = q.merge(m, on=["a0010", "wave"], how="left", validate="one_to_one",
                     indicator=True)
    audit.update({
        "status": "audited",
        "france_quarterly_rows": int(len(q)),
        "quarterly_waves": sorted(map(int, q.wave.unique())),
        "monthly_exact_key_match_rows": int(linked._merge.eq("both").sum()),
        "monthly_exact_key_match_rate": float(linked._merge.eq("both").mean()),
        "employment_status_codes": {
            "1": "employed", "2": "unemployed", "3": "retired", "4": "other"
        },
        "outcomes": {
            "q2302": "probability (0-100) of finding an acceptable job within 3 months; unemployed respondents only",
            "q2352": "probability (0-100) of losing current job within 3 months; employed respondents only"
        },
        "matching_rule": "exact A0010 x A0030 match; no imputation or nearest-wave linkage"
    })
    linked = linked.loc[linked._merge.eq("both")].drop(columns="_merge")
    base = ["c3010", "c3110", "income_q_q", "age_2_q", "age_3_q", "age_4_q"]
    specs = {
        "M0": base,
        "M1": base + ["c1120"],
        "M2": base + ["c1120", "u_it"],
        "M3": base + ["c1120", "u_it", "mu_loo", "d_loo"]
    }
    results = {}
    for outcome, status_code, status_label in [
        ("q2302", 2, "unemployed_job_finding"),
        ("q2352", 1, "employed_job_loss")
    ]:
        eligible = linked.loc[quarterly_target_mask(linked, outcome)].copy()
        eligible_n = int(len(eligible))
        eligible_respondents = int(eligible.a0010.nunique())
        needed = sorted(set(base + ["c1120", "u_it", "mu_loo", "d_loo",
                                    "wgt_q", outcome]))
        sample = eligible.dropna(subset=needed)
        sample = sample.loc[sample.wgt_q > 0].copy()
        panel_diagnostics = quarterly_panel_diagnostics(sample, outcome)
        summary = {
            "status": "insufficient_data",
            "eligible_n_before_complete_case": eligible_n,
            "eligible_respondents_before_complete_case": eligible_respondents,
            "nobs": int(len(sample)),
            "unique_respondents": int(sample.a0010.nunique()),
            "waves": sorted(map(int, sample.wave.unique())),
            "panel_diagnostics": panel_diagnostics,
            "outcome": outcome,
            "employment_population": status_label,
            "models": {}
        }
        # Require enough repeated observations to identify two-way fixed effects.
        if len(sample) >= 100 and sample.a0010.nunique() >= 30 and sample.wave.nunique() >= 4:
            sample = sample.set_index(["a0010", "wave"]).sort_index()
            all_fits_succeeded = True
            for model_name, predictors in specs.items():
                formula = outcome + " ~ 1 + " + " + ".join(predictors) + " + EntityEffects + TimeEffects"
                model_results = {}
                for weight_label, weight_arg in [("weighted", sample.wgt_q), ("unweighted", None)]:
                    fit_data = {"data": sample, "drop_absorbed": True, "check_rank": False}
                    if weight_arg is not None:
                        fit_data["weights"] = weight_arg
                    try:
                        mod = PanelOLS.from_formula(formula, **fit_data)
                    except Exception as exc:
                        all_fits_succeeded = False
                        model_results[f"{weight_label}_model_setup"] = {
                            "status": "failed", "reason": f"{type(exc).__name__}: {exc}"
                        }
                        continue
                    for covariance_label, covariance_args in [
                        ("respondent_clustered", {"cov_type": "clustered", "cluster_entity": True}),
                        ("two_way_clustered", {"cov_type": "clustered", "cluster_entity": True, "cluster_time": True})
                    ]:
                        try:
                            fit = mod.fit(**covariance_args)
                            model_results[f"{weight_label}_{covariance_label}"] = {
                                "status": "estimated",
                                "nobs": int(fit.nobs),
                                "params": {k: float(v) for k, v in fit.params.items()},
                                "std_errors": {k: float(v) for k, v in fit.std_errors.items()},
                                "pvalues": {k: float(v) for k, v in fit.pvalues.items()},
                                "covariance": covariance_label,
                                "weight": "WGT_Q" if weight_arg is not None else "unweighted"
                            }
                        except Exception as exc:
                            all_fits_succeeded = False
                            model_results[f"{weight_label}_{covariance_label}"] = {
                                "status": "failed", "reason": f"{type(exc).__name__}: {exc}"
                            }
                summary["models"][model_name] = model_results
            summary["status"] = "estimated" if all_fits_succeeded else "partially_estimated"
        results[status_label] = summary
    audit["analyses"] = results
    analysis_statuses = [v.get("status") for v in results.values()]
    audit["status"] = (
        "estimated" if analysis_statuses and all(s == "estimated" for s in analysis_statuses)
        else "partially_estimated" if any(s in ("estimated", "partially_estimated") for s in analysis_statuses)
        else "insufficient_data"
    )
    audit["interpretation_guardrail"] = (
        "These are subjective three-month labour-market probabilities, not realised transitions "
        "or official unemployment rates. Associations are not causal. Q2302/Q2352 are estimated "
        "in separate status-eligible populations."
    )
    (outdir / "quarterly_employment_analysis.json").write_text(
        json.dumps(audit, indent=2, ensure_ascii=False), encoding="utf-8")
    return audit

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--config",default="config/study.yml")
    ap.add_argument("--model-config",default="config/model_spec.yml")
    args=ap.parse_args()
    cp=(ROOT/args.config).resolve(); mp=(ROOT/args.model_config).resolve()
    cfg=yml(cp); spec=yml(mp)
    raw=(ROOT/cfg.get("raw_dir","data/raw")).resolve()
    root=(ROOT/cfg.get("output_dir","outputs")).resolve()
    runid=datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out=root/runid; out.mkdir(parents=True,exist_ok=False)
    manifest={"project":"PSYCHOBUSINESS_WPIV","run_id":runid,"python":sys.version,
      "platform":platform.platform(),"config_sha256":digest(cp),"model_spec_sha256":digest(mp),
      "stages":{},"estimation_spec_status":spec.get("status")}
    try:
        rawdata,audits=load_data(raw)
        d=construct_features(rawdata)
        d,g=add_group_stats(d)
        quarterly_employment=run_quarterly_employment_analysis(d,out)
        manifest["stages"]["quarterly_employment_analysis"]=quarterly_employment.get("status","unknown")
        panel=make_panel(d)
        # Aggregate-only wave descriptives; never export A0010 or row-level microdata.
        wave=d.groupby("wave").agg(n_france=("a0010","size"),n_U_valid=("u_it","count"),
          mean_U=("u_it","mean"),sd_U=("u_it","std"),mean_C1120=("c1120","mean"),
          sd_C1120=("c1120","std"),n_C6120=("c6120","count")).reset_index()
        wave["month"]=wave.wave.map(wave_month)
        group=g.groupby("wave").agg(n_income_cells=("income_q","count"),
          mean_D_g=("d_g","mean"),mean_group_mu=("mu_g","mean"),
          mean_weighted_IQR_C1120=("iqr_g","mean"),mean_weighted_MAD_C1120=("mad_g","mean"),
          min_group_ess=("n_eff","min"),max_group_ess=("n_eff","max")).reset_index()
        wave=wave.merge(group,on="wave",how="left")
        wave.to_csv(out/"wave_descriptives.csv",index=False)
        # Row-level panel dataset is never saved. Only aggregate counts are reported.
        audit={"files":audits,"rows_france":int(len(d)),
          "duplicate_respondent_wave":0,"first_wave":int(d.wave.min()),
          "last_wave":int(d.wave.max()),"waves":sorted(map(int,d.wave.unique())),
          "instrument_by_wave":{"C1150":"waves <=30","C1152":"waves >=31"},
          "six_bin_harmonisation":"protocol v0.2; C1150 7+8/6/5/4/3/1+2; C1152 8+9+10/7/6/5/4/1+2+3",
          "probability_sum_tolerance_points":TOL,"valid_probability_rows":int(d.prob_valid.sum()),
          "invalid_probability_rows":int((~d.prob_valid).sum()),
          "group_definition":"B7040_QUINTILE x wave","minimum_group_effective_n":MIN_GROUP_ESS,
          "group_cells_below_threshold":int((g.n_eff<MIN_GROUP_ESS).sum()),
          "weights":"WGT; positive values only","age_control":"A1010_AGE_PREC categorical: 1=18-34, 2=35-49, 3=50-70, 4=71+","no_microdata_export":True}
        (out/"data_audit.json").write_text(json.dumps(audit,indent=2,ensure_ascii=False),encoding="utf-8")
        manifest["stages"]["data_audit"]="passed"
        manifest["stages"]["six_bin_harmonisation_and_U_it"]="passed"
        manifest["stages"]["leave_one_out_D_gt"]="passed"
        manifest["stages"]["descriptives"]="passed"
        manifest["sample_panel"]={"respondent_wave_rows":int(len(panel)),
          "unique_respondents":int(panel.a0010.nunique()),
          "linked_t_to_t1":int(panel.c6120_next.notna().sum())}
        x,models=fit_models(panel,out)
        manifest["stages"]["M0_M2_individual_estimation"]="passed"
        manifest["stages"]["M0_M3_group_estimation"]="passed" if isinstance(models["group_sample"],dict) and "M3" in models["group_sample"] else "blocked_group_effective_n"
        manifest["estimation_sample_sizes"]={"individual_M2_n":models["individual_sample"]["M2"]["nobs"],"group_M3_n":models["group_sample"].get("M3",{}).get("nobs") if "M3" in models["group_sample"] else 0}
        manifest["hypotheses"]=models["hypothesis_tests"]
        manifest["stages"]["temporal_holdout"]=temporal_holdout(panel,out)
        manifest["stages"]["secondary_analyses"]=secondary(panel,out)
        manifest["overall_status"]="COMPLETED_WITH_DOCUMENTED_SECONDARY_LIMITS" if manifest["stages"]["M0_M3_group_estimation"]=="passed" else "PARTIAL_SUCCESS_H2_GROUP_SAMPLE_BLOCKED"
        code=0
    except Exception as e:
        manifest["overall_status"]="FAILED"; manifest["error"]=f"{type(e).__name__}: {e}"
        raise
    finally:
        manifest["finished_utc"]=datetime.now(timezone.utc).isoformat()
        (out/"run_manifest.json").write_text(json.dumps(manifest,indent=2,ensure_ascii=False,default=str),encoding="utf-8")
        print(json.dumps(manifest,indent=2,ensure_ascii=False,default=str))
    return code

if __name__=="__main__": raise SystemExit(main())
