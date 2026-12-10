#!/usr/bin/env python3
"""Temporal stability check for the CES Monthly qualitative MCA block."""
from __future__ import annotations
import itertools, json
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.preprocessing import OneHotEncoder

ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/"data"/"raw"/"ecb.CES_data_2026_monthly.en.csv"
WAVES=["73","76","79","80","81"]
ACTIVE=["c1010","c1110","c1210","c2110","c3010","c3110","c3210","c4010","c6010","c6110","c7010","c7111","c7121"]
ID="a0010"; COUNTRY="a0020"; ROUND="a0030"; WEIGHT="wgt"
DROP={"-888","-666","-777","-555"}

def clean(v):
    if pd.isna(v): return pd.NA
    s=str(v).strip()
    try:
        f=float(s)
        if np.isfinite(f) and f.is_integer(): return str(int(f))
    except (ValueError,TypeError): pass
    return s

def fit(x,w,label):
    n=len(x); j=len(ACTIVE)
    if n<500:return {"sample":label,"n":n,"status":"insufficient_n"}
    enc=OneHotEncoder(handle_unknown="ignore",sparse_output=True,dtype=np.float64)
    z=enc.fit_transform(x[ACTIVE].astype(str))
    w=np.asarray(w,dtype=float); sw=float(w.sum())
    b=(z.T@z.multiply(w[:,None])).toarray()
    m=np.asarray(z.T@w).ravel()/(sw*j)
    s=(b/(sw*j*j)-np.outer(m,m))/np.sqrt(np.outer(m,m))
    vals,vecs=np.linalg.eigh(s); ix=np.argsort(vals)[::-1]
    vals=np.clip(vals[ix],0,None); vecs=vecs[:,ix]
    total=float(vals.sum()); expected=(z.shape[1]-j)/j
    if abs(total-expected)>1e-5:raise ValueError(f"{label}: inertia identity {total} != {expected}")
    k=min(5,int((vals>1e-12).sum()))
    contrib={v:np.zeros(k) for v in ACTIVE}; q=0
    for v,cats in zip(ACTIVE,enc.categories_):
        for _ in cats:contrib[v]+=vecs[q,:k]**2; q+=1
    contrib={v:[round(float(a*100),5) for a in ar] for v,ar in contrib.items()}
    return {"sample":label,"n":n,"categories":int(z.shape[1]),"weight_sum":round(sw,5),
      "status":"ok","total_inertia":round(total,8),
      "eigenvalues":[round(float(v),8) for v in vals[:k]],
      "explained_inertia_pct":[round(float(v/total*100),5) for v in vals[:k]],
      "cumulative_first5_pct":round(float(vals[:k].sum()/total*100),5),
      "variable_contributions_pct":contrib}

def corr(a,b):
    return float(np.corrcoef(a,b)[0,1]) if np.std(a)>0 and np.std(b)>0 else -1.0

def main():
    use=[ID,COUNTRY,ROUND,WEIGHT]+ACTIVE
    cols=pd.read_csv(RAW,nrows=0).columns.tolist()
    missing=sorted(set(use)-set(cols))
    if missing:raise ValueError(f"Missing columns: {missing}")
    raw=pd.read_csv(RAW,usecols=use,dtype=str,low_memory=False)
    raw[ROUND]=raw[ROUND].map(clean)
    raw[COUNTRY]=raw[COUNTRY].astype("string").str.strip()
    raw[WEIGHT]=pd.to_numeric(raw[WEIGHT],errors="coerce")
    for v in ACTIVE:
        raw[v]=raw[v].map(clean).replace(list(DROP),pd.NA)
    models=[]; frequency=[]
    for wave in WAVES:
        r=raw.loc[raw[ROUND].eq(wave)].copy()
        ok=r[ACTIVE].notna().all(axis=1)&r[COUNTRY].notna()&r[WEIGHT].gt(0)
        x=r.loc[ok,ACTIVE].reset_index(drop=True); w=r.loc[ok,WEIGHT].to_numpy(float)
        model=fit(x,w,f"wave_{wave}_weighted")
        model.update({"wave":wave,"raw_n":int(len(r)),"complete_case_pct":round(100*len(x)/len(r),5) if len(r) else None,
          "countries":sorted([str(c) for c in r.loc[ok,COUNTRY].unique()]),
          "explicit_dk_rows":int(x.eq("-999").any(axis=1).sum())})
        models.append(model)
        for v in ACTIVE:
            counts=x[v].value_counts(dropna=False)
            denom=len(x)
            for category,count in counts.items():
                frequency.append({"wave":wave,"variable":v,"category":str(category),
                  "n":int(count),"pct":round(100*count/denom,5) if denom else None})
    ref=next((m for m in models if m.get("wave")=="81" and m.get("status")=="ok"),None)
    comparisons=[]
    if ref:
        base=np.array([ref["variable_contributions_pct"][v] for v in ACTIVE])
        for model in models:
            if model.get("status")!="ok" or model.get("wave")=="81":continue
            arr=np.array([model["variable_contributions_pct"][v] for v in ACTIVE])
            matrix=np.array([[corr(base[:,i],arr[:,q]) for q in range(arr.shape[1])] for i in range(base.shape[1])])
            perms=list(itertools.permutations(range(arr.shape[1]),base.shape[1]))
            assignment=max(perms,key=lambda p:sum(matrix[i,p[i]] for i in range(base.shape[1])))
            comparisons.append({"wave":model["wave"],"n":model["n"],
              "same_axis_correlations":[round(float(matrix[i,i]),6) for i in range(base.shape[1])],
              "matched_axis_indices_1based":[int(v+1) for v in assignment],
              "matched_axis_correlations":[round(float(matrix[i,assignment[i]]),6) for i in range(base.shape[1])]})
    report={"status":"monthly_mca_temporal_stability","waves":WAVES,"reference_wave":"81",
      "active_variables":ACTIVE,"wave_models":models,"comparisons_to_wave81":comparisons,
      "category_frequency_audit":frequency,
      "guardrails":[
       "Each wave is fitted separately with the same 13 qualitative variables and CES blended weights.",
       "The 2026 CES panel may contain repeated respondents across waves; wave fits are temporal replications, not independent samples.",
       "Contribution-profile matching is descriptive and does not establish measurement invariance.",
       "Natural ordering is ignored by nominal MCA; ordinal sensitivity is still required.",
       "The probability vectors, open-ended numeric items, trust 0-10 scales and multiple-response grids remain separate blocks."
      ]}
    out=ROOT/"outputs"/"psychobusiness_monthly_mca_temporal_stability.json"
    out.parent.mkdir(exist_ok=True);out.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps({"status":report["status"],"waves":len(models),
      "complete_cases":{m["wave"]:m["n"] for m in models},"output":str(out.relative_to(ROOT))}))

if __name__=="__main__":main()
