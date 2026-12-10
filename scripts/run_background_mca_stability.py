#!/usr/bin/env python3
"""Country and split-half stability diagnostics for the CES Background MCA."""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.preprocessing import OneHotEncoder

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "ecb.CES_data_background.en.csv"
ACTIVE = ["b4010","b4020","b4050","b4100","b4150","b5010","b5020","b5030","b5040","b5050"]
ANSWER_MAPS = {
 "b5020":{"1":"correct","2":"incorrect","3":"incorrect","4":"dont_know"},
 "b5030":{"1":"incorrect","2":"incorrect","3":"correct","4":"dont_know"},
 "b5040":{"1":"incorrect","2":"correct","3":"dont_know"},
 "b5050":{"1":"incorrect","2":"correct","3":"incorrect","4":"incorrect","5":"dont_know"},
}
SPECIAL = {"-888":pd.NA,"-999":"dont_know","-666":"prefer_not_to_answer","-777":"not_applicable_unresolved","-555":"special_unresolved"}

def fit_mca(frame: pd.DataFrame, label: str) -> dict:
    n=len(frame); j=len(ACTIVE)
    if n < 1000:
        return {"sample":label,"n":n,"status":"insufficient_n"}
    enc=OneHotEncoder(handle_unknown="ignore",sparse_output=True,dtype=np.float64)
    z=enc.fit_transform(frame[ACTIVE].astype(str))
    masses=np.asarray(z.sum(axis=0)).ravel()/(n*j)
    keep=masses>0
    burt=(z.T@z).toarray()
    outer=np.outer(masses,masses)
    s=(burt/(n*j*j)-outer)/np.sqrt(outer)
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
    return {"sample":label,"n":n,"status":"ok","categories":int(z.shape[1]),
      "total_inertia":round(total,8),"theoretical_inertia":round(expected,8),
      "eigenvalues":[round(float(x),8) for x in vals[:k]],
      "explained_inertia_pct":shares,"cumulative_first5_pct":round(sum(shares),5),
      "variable_contributions_pct":contrib}

def main():
    header=pd.read_csv(RAW,nrows=0).columns.str.lower().tolist()
    required=["a0020"]+ACTIVE
    missing=sorted(set(required)-set(header))
    if missing: raise ValueError(f"Missing required columns: {missing}")
    raw=pd.read_csv(RAW,usecols=required,dtype=str,low_memory=False)
    country=raw.a0020.astype("string").str.strip()
    x=raw[ACTIVE].copy()
    for v in ACTIVE:
        x[v]=x[v].astype("string").str.strip().replace(SPECIAL)
        if v in ANSWER_MAPS: x[v]=x[v].map(ANSWER_MAPS[v]).astype("string")
    complete=x.notna().all(axis=1)&country.notna()
    x=x.loc[complete].reset_index(drop=True); country=country.loc[complete].reset_index(drop=True)
    results=[fit_mca(x,"pooled_complete_cases")]
    country_results=[]
    for code in sorted(country.unique()):
        mask=country.eq(code).to_numpy()
        country_results.append(fit_mca(x.loc[mask].reset_index(drop=True),f"country_{code}"))
    results.extend(country_results)
    # Reproducible split halves, stratified by country to retain country composition.
    rng=np.random.default_rng(20261210)
    half=np.zeros(len(x),dtype=bool)
    for code in sorted(country.unique()):
        ix=np.flatnonzero(country.eq(code).to_numpy())
        rng.shuffle(ix)
        half[ix[:len(ix)//2]]=True
    results.append(fit_mca(x.loc[half].reset_index(drop=True),"split_half_A"))
    results.append(fit_mca(x.loc[~half].reset_index(drop=True),"split_half_B"))
    pooled=results[0]
    comparisons=[]
    if pooled["status"]=="ok":
        base=np.array([pooled["variable_contributions_pct"][v] for v in ACTIVE])
        for item in results[1:]:
            if item["status"]!="ok": continue
            arr=np.array([item["variable_contributions_pct"][v] for v in ACTIVE])
            same=[]; best=[]
            for axis in range(min(base.shape[1],arr.shape[1])):
                a=base[:,axis]; b=arr[:,axis]
                same.append(float(np.corrcoef(a,b)[0,1]) if np.std(a)>0 and np.std(b)>0 else None)
                scores=[]
                for other in range(arr.shape[1]):
                    c=arr[:,other]
                    scores.append(float(np.corrcoef(a,c)[0,1]) if np.std(a)>0 and np.std(c)>0 else -1)
                best.append(max(scores) if scores else None)
            comparisons.append({"sample":item["sample"],"n":item["n"],
              "same_axis_contribution_profile_correlations":same,
              "best_matched_axis_profile_correlations":best})
    report={"status":"background_mca_country_split_stability","seed":20261210,
      "complete_case_n":len(x),"countries":sorted([str(c) for c in country.unique()]),
      "active_variables":ACTIVE,"model_results":results,
      "pooled_profile_comparisons":comparisons,
      "interpretation_guardrails":[
       "Country-specific MCAs are unweighted because Background has no released sampling weight.",
       "Axis numbers are not intrinsically aligned across separate MCA fits; best-matched profile correlations are descriptive diagnostics, not formal measurement-invariance tests.",
       "Contribution-profile correlations do not establish construct validity or respondent-level score reliability.",
       "Small samples, rare categories and country-specific response coding may affect stability."
      ]}
    out=ROOT/"outputs"/"psychobusiness_background_mca_stability.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps({"status":report["status"],"complete_case_n":len(x),
      "countries":len(report["countries"]),"models":len(results),"output":str(out.relative_to(ROOT))}))

if __name__=="__main__": main()
