#!/usr/bin/env python3
"""Wave-81 weighted/unweighted MCA pilot for the CES Monthly qualitative block.

No respondent-level coordinates are exported. Explicit -999 unknowns are retained
in the baseline and excluded only in a separately labelled sensitivity.
"""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.preprocessing import OneHotEncoder

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "ecb.CES_data_2026_monthly.en.csv"
WAVE = "81"
ACTIVE = [
 "c1010","c1110","c1210","c2110","c3010","c3110","c3210",
 "c4010","c6010","c6110","c7010","c7111","c7121"
]
ID="a0010"; COUNTRY="a0020"; ROUND="a0030"; WEIGHT="wgt"
DROP_CODES={"-888","-666","-777","-555"}

def clean_code(value):
    if pd.isna(value): return pd.NA
    s=str(value).strip()
    try:
        f=float(s)
        if np.isfinite(f) and f.is_integer(): return str(int(f))
    except (ValueError,TypeError): pass
    return s

def fit_mca(frame: pd.DataFrame, weights: np.ndarray, label: str) -> dict:
    n=len(frame); j=len(ACTIVE)
    if n < 500:
        return {"sample":label,"n":n,"status":"insufficient_n"}
    enc=OneHotEncoder(handle_unknown="ignore",sparse_output=True,dtype=np.float64)
    z=enc.fit_transform(frame[ACTIVE].astype(str))
    w=np.asarray(weights,dtype=np.float64)
    if len(w)!=n or np.any(~np.isfinite(w)) or np.any(w<=0):
        raise ValueError(f"{label}: invalid weights")
    sw=float(w.sum())
    zw=z.multiply(w[:,None])
    burt=(z.T@zw).toarray()
    masses=np.asarray(z.T@w).ravel()/(sw*j)
    outer=np.outer(masses,masses)
    s=(burt/(sw*j*j)-outer)/np.sqrt(outer)
    vals,vecs=np.linalg.eigh(s)
    order=np.argsort(vals)[::-1]
    vals=np.clip(vals[order],0,None); vecs=vecs[:,order]
    total=float(vals.sum())
    expected=(z.shape[1]-j)/j
    if abs(total-expected)>1e-5:
        raise ValueError(f"{label}: inertia identity failed {total} != {expected}")
    k=min(5,int((vals>1e-12).sum()))
    contributions={v:np.zeros(k) for v in ACTIVE}
    idx=0
    for variable,cats in zip(ACTIVE,enc.categories_):
        for _ in cats:
            contributions[variable]+=vecs[idx,:k]**2
            idx+=1
    contrib={v:[round(float(x*100),5) for x in arr] for v,arr in contributions.items()}
    shares=[round(float(x/total*100),5) for x in vals[:k]]
    return {"sample":label,"n":n,"weight_sum":round(sw,6),"categories":int(z.shape[1]),
      "status":"ok","total_inertia":round(total,8),"theoretical_inertia":round(expected,8),
      "eigenvalues":[round(float(x),8) for x in vals[:k]],
      "explained_inertia_pct":shares,"cumulative_first5_pct":round(sum(shares),5),
      "variable_contributions_pct":contrib}

def corr(a,b):
    return float(np.corrcoef(a,b)[0,1]) if np.std(a)>0 and np.std(b)>0 else None

def main():
    needed=[ID,COUNTRY,ROUND,WEIGHT]+ACTIVE
    header=pd.read_csv(RAW,nrows=0).columns.tolist()
    missing=sorted(set(needed)-set(header))
    if missing: raise ValueError(f"Missing required columns: {missing}")
    raw=pd.read_csv(RAW,usecols=needed,dtype=str,low_memory=False)
    raw[ROUND]=raw[ROUND].map(clean_code)
    raw=raw.loc[raw[ROUND].eq(WAVE)].copy()
    if raw.empty: raise ValueError(f"No observations for wave {WAVE}")
    raw[COUNTRY]=raw[COUNTRY].astype("string").str.strip()
    raw[WEIGHT]=pd.to_numeric(raw[WEIGHT],errors="coerce")
    for v in ACTIVE:
        raw[v]=raw[v].map(clean_code)
        raw[v]=raw[v].replace(list(DROP_CODES),pd.NA)
    complete=raw[ACTIVE].notna().all(axis=1)&raw[COUNTRY].notna()&raw[WEIGHT].gt(0)
    x=raw.loc[complete,ACTIVE].reset_index(drop=True)
    country=raw.loc[complete,COUNTRY].reset_index(drop=True)
    weight=raw.loc[complete,WEIGHT].to_numpy(dtype=float)
    # DK retained in baseline; explicit unknown sensitivity is listwise deletion.
    baseline=fit_mca(x,weight,"wave81_weighted_baseline")
    unweighted=fit_mca(x,np.ones(len(x)),"wave81_unweighted_comparison")
    dk_mask=~x.eq("-999").any(axis=1)
    no_dk=fit_mca(x.loc[dk_mask].reset_index(drop=True),weight[dk_mask.to_numpy()],"wave81_weighted_no_dk")
    countries=[]
    for code in sorted(country.unique()):
        m=country.eq(code).to_numpy()
        countries.append(fit_mca(x.loc[m].reset_index(drop=True),weight[m],f"country_{code}_weighted"))
    # Reproducible split halves stratified by country.
    rng=np.random.default_rng(20261210)
    half=np.zeros(len(x),dtype=bool)
    for code in sorted(country.unique()):
        ix=np.flatnonzero(country.eq(code).to_numpy())
        rng.shuffle(ix); half[ix[:len(ix)//2]]=True
    a=fit_mca(x.loc[half].reset_index(drop=True),weight[half],"split_half_A_weighted")
    b=fit_mca(x.loc[~half].reset_index(drop=True),weight[~half],"split_half_B_weighted")
    comparisons=[]
    if baseline["status"]=="ok":
        base=np.array([baseline["variable_contributions_pct"][v] for v in ACTIVE])
        for item in countries+[a,b]:
            if item["status"]!="ok": continue
            arr=np.array([item["variable_contributions_pct"][v] for v in ACTIVE])
            same=[corr(base[:,i],arr[:,i]) for i in range(min(base.shape[1],arr.shape[1]))]
            best=[]
            for i in range(min(base.shape[1],arr.shape[1])):
                best.append(max([corr(base[:,i],arr[:,q]) for q in range(arr.shape[1]) if corr(base[:,i],arr[:,q]) is not None],default=None))
            comparisons.append({"sample":item["sample"],"n":item["n"],
              "same_axis_profile_correlations":same,"best_matched_axis_profile_correlations":best})
    report={"status":"monthly_wave81_mca_pilot","wave":81,"seed":20261210,
      "raw_wave_n":int(len(raw)),"complete_case_n":int(len(x)),
      "complete_case_pct":round(100*len(x)/len(raw),5),
      "countries":sorted([str(c) for c in country.unique()]),
      "active_variables":ACTIVE,
      "explicit_dk_rows":int(x.eq("-999").any(axis=1).sum()),
      "special_code_exclusions":{v:{code:int((raw[v]==code).sum()) for code in DROP_CODES if (raw[v]==code).any()} for v in ACTIVE},
      "weighted_baseline":baseline,"unweighted_comparison":unweighted,
      "weighted_no_dk_sensitivity":no_dk,"country_models":countries,
      "split_half_models":[a,b],"pooled_profile_comparisons":comparisons,
      "guardrails":[
       "Wave 81 is a single-wave cross-sectional pilot; it is not a longitudinal measurement test.",
       "The 13 active variables are qualitative responses and are treated nominally by MCA despite some natural ordering.",
       "The baseline uses the released blended sampling weight; the unweighted fit is a sensitivity comparison.",
       "The -999 explicit unknown category is retained in baseline; no-DK results use listwise deletion and may be selection-biased.",
       "Country-specific contribution-profile correlations are descriptive, not formal measurement-invariance tests.",
       "The probability vectors, numeric open-ended responses, trust 0-10 scales and multiple-response grids are deliberately excluded from this MCA block."
      ]}
    out=ROOT/"outputs"/"psychobusiness_monthly_wave81_mca_pilot.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps({"status":report["status"],"wave_n":len(raw),"complete_case_n":len(x),
      "countries":len(report["countries"]),"models":2+1+len(countries)+2,"output":str(out.relative_to(ROOT))}))

if __name__=="__main__": main()
