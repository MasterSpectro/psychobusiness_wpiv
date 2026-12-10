#!/usr/bin/env python3
"""Block-balanced exploratory MFA bridge: CES Background and Monthly wave 81."""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
BG = ROOT / "data" / "raw" / "ecb.CES_data_background.en.csv"
MO = ROOT / "data" / "raw" / "ecb.CES_data_2026_monthly.en.csv"
ID, COUNTRY, WAVE, WEIGHT = "a0010", "a0020", "a0030", "wgt"
BG_ITEMS = ["b4010","b4020","b4050","b4100","b4150","b5010","b5020","b5030","b5040","b5050"]
KNOWLEDGE_KEYS = {"b5020":{"1":"correct","2":"incorrect","3":"incorrect","4":"dont_know"},
                  "b5030":{"1":"incorrect","2":"incorrect","3":"correct","4":"dont_know"},
                  "b5040":{"1":"incorrect","2":"correct","3":"dont_know"},
                  "b5050":{"1":"incorrect","2":"correct","3":"incorrect","4":"incorrect","5":"dont_know"}}
SPECIAL = {"-888":None,"-999":"dont_know","-666":"prefer_not_to_answer",
           "-777":"not_applicable_unresolved","-555":"special_unresolved"}
FAMILIES = {"price":[f"c1152_{i}" for i in range(1,11)],
            "home_price":[f"c2151_{i}" for i in range(1,11)],
            "income":[f"c3251_{i}" for i in range(1,11)]}
ASC = [10,9,8,7,6,5,4,3,2,1]
MID = np.array([-14.,-10.,-6.,-3.,-1.,1.,3.,6.,10.,14.])
ERPS_MAX = 2.25

def clean_id(x):
    if pd.isna(x): return None
    s = str(x).strip()
    try:
        f = float(s)
        if np.isfinite(f) and f.is_integer(): return str(int(f))
    except (ValueError, TypeError): pass
    return s

def probability_features(frame):
    out = {}
    validity = {}
    for family, cols in FAMILIES.items():
        mat = frame[[cols[i-1] for i in ASC]].apply(pd.to_numeric, errors="coerce").to_numpy(float)
        complete = np.isfinite(mat).all(axis=1)
        in_range = ((mat >= 0) & (mat <= 100)).all(axis=1)
        sum100 = np.isclose(mat.sum(axis=1), 100, atol=1e-8, rtol=0)
        valid = complete & in_range & sum100
        mam = np.full(len(frame), np.nan)
        erps = np.full(len(frame), np.nan)
        for ix in np.flatnonzero(valid):
            p = mat[ix] / 100.0
            mam[ix] = float(p @ MID)
            cdf = np.cumsum(p)[:-1]
            erps[ix] = float(np.sum(cdf * (1.0-cdf)) / ERPS_MAX)
        out[f"{family}_mam"] = mam
        out[f"{family}_erps"] = erps
        validity[family] = {"valid_vectors": int(valid.sum()), "invalid_or_incomplete": int((~valid).sum())}
    return pd.DataFrame(out), validity

def weighted_mean_sd(x, w):
    sw = w.sum()
    mu = (x*w[:,None]).sum(axis=0)/sw
    var = (w[:,None]*(x-mu)**2).sum(axis=0)/sw
    return mu, np.sqrt(np.maximum(var, 0))

def mca_block(x, w):
    """Weighted centered complete-disjunctive matrix with MCA chi-square scaling."""
    mats, names = [], []
    j = x.shape[1]
    for variable in x.columns:
        values = x[variable].astype(str)
        levels = sorted(values.unique())
        g = np.column_stack([(values.to_numpy() == lev).astype(float) for lev in levels])
        mass = (w @ g) / w.sum()
        keep = mass > 0
        g, mass = g[:,keep], mass[keep]
        kept_levels = [lev for lev, ok in zip(levels, keep) if ok]
        z = (g - mass[None,:]) / np.sqrt(mass[None,:]) / np.sqrt(j)
        mats.append(z)
        names.extend([f"{variable}={lev}" for lev in kept_levels])
    return np.column_stack(mats), names

def fit_mfa(bg, quant, w):
    blocks = {}
    names = {}
    blocks["background"], names["background"] = mca_block(bg, w)
    mu, sd = weighted_mean_sd(quant.to_numpy(float), w)
    if np.any(sd <= 1e-12):
        raise ValueError("Zero-variance Monthly probability feature in linked sample")
    blocks["monthly_probability"] = (quant.to_numpy(float)-mu)/sd
    names["monthly_probability"] = list(quant.columns)
    scaled, scales = {}, {}
    for key, x in blocks.items():
        gram = (x.T*w) @ x / w.sum()
        eig = np.linalg.eigvalsh(gram)
        leading = float(np.sqrt(max(eig.max(), 0)))
        if not np.isfinite(leading) or leading <= 1e-12:
            raise ValueError(f"Block {key} has no positive inertia")
        scales[key] = leading
        scaled[key] = x/leading
    joined = np.column_stack([scaled["background"], scaled["monthly_probability"]])
    gram = (joined.T*w) @ joined / w.sum()
    vals, vecs = np.linalg.eigh(gram)
    order = np.argsort(vals)[::-1]
    vals, vecs = np.maximum(vals[order], 0), vecs[:,order]
    q = min(5, int((vals > 1e-10).sum()))
    eig = vals[:q]
    offset = 0
    contributions = {key: [] for key in scaled}
    projected = {}
    for key, x in scaled.items():
        width = x.shape[1]
        v = vecs[offset:offset+width,:q]
        score = x @ v
        projected[key] = score
        contributions[key] = [
            float(np.sum(w*score[:,k]**2)/w.sum()/eig[k]) if eig[k] > 0 else None
            for k in range(q)
        ]
        offset += width
    cross_corr, covariance_share = [], []
    for k in range(q):
        a, b = projected["background"][:,k], projected["monthly_probability"][:,k]
        ma, mb = np.average(a,weights=w), np.average(b,weights=w)
        va = np.average((a-ma)**2,weights=w); vb=np.average((b-mb)**2,weights=w)
        cov = np.average((a-ma)*(b-mb),weights=w)
        cross_corr.append(float(cov/np.sqrt(va*vb)) if va>0 and vb>0 else None)
        covariance_share.append(float(2*cov/eig[k]) if eig[k] > 0 else None)
    return {
        "n": int(len(bg)), "eigenvalues": eig.tolist(),
        "explained_variance_pct": (100*eig/vals.sum()).tolist(),
        "cumulative_first5_pct": float(100*eig.sum()/vals.sum()),
        "block_variance_shares_by_axis": contributions,
        "cross_block_covariance_share_by_axis": covariance_share,
        "within_axis_background_monthly_score_correlations": cross_corr,
        "block_leading_singular_values_before_mfa_scaling": scales,
        "feature_names": names,
        "guardrail": "Global axes are shared statistical components, not validated latent psychological constructs."
    }

def main():
    bg = pd.read_csv(BG, usecols=[ID]+BG_ITEMS, dtype=str, low_memory=False)
    bg[ID] = bg[ID].map(clean_id)
    if bg[ID].duplicated().any():
        raise ValueError("Background file has duplicate respondent IDs; resolve before linking.")
    for v in BG_ITEMS:
        s = bg[v].astype("string").str.strip()
        if v in KNOWLEDGE_KEYS:
            mapped = s.map(KNOWLEDGE_KEYS[v])
            mapped = mapped.mask(s.eq("-999"), "dont_know")
            bg[v] = mapped
        else:
            bg[v] = s.replace(SPECIAL)
    mo_cols = [ID,COUNTRY,WAVE,WEIGHT]+[c for cols in FAMILIES.values() for c in cols]
    mo = pd.read_csv(MO, usecols=mo_cols, dtype=str, low_memory=False)
    mo[ID] = mo[ID].map(clean_id)
    mo[WAVE] = mo[WAVE].astype(str).str.strip()
    mo = mo.loc[mo[WAVE].eq("81")].copy()
    if mo[ID].duplicated().any():
        raise ValueError("Monthly wave 81 has duplicate respondent IDs.")
    mo[WEIGHT] = pd.to_numeric(mo[WEIGHT], errors="coerce")
    prob, vector_audit = probability_features(mo)
    mo = pd.concat([mo.reset_index(drop=True),prob],axis=1)
    linked = mo.merge(bg,on=ID,how="inner",validate="one_to_one")
    features = list(prob.columns)
    complete = linked[BG_ITEMS+features+[COUNTRY,WEIGHT]].notna().all(axis=1) & linked[WEIGHT].gt(0)
    x = linked.loc[complete].copy().reset_index(drop=True)
    if len(x) < 1000:
        raise ValueError(f"Too few complete linked cases for multiblock analysis: {len(x)}")
    bgx = x[BG_ITEMS].copy()
    qx = x[features].astype(float).copy()
    w = x[WEIGHT].astype(float).to_numpy()
    weighted = fit_mfa(bgx,qx,w)
    unweighted = fit_mfa(bgx,qx,np.ones(len(x)))
    report = {
        "status":"exploratory_block_balanced_mfa_background_monthly_wave81",
        "wave":81,
        "monthly_raw_n":int(len(mo)),
        "background_raw_n":int(len(bg)),
        "linked_n":int(len(linked)),
        "complete_linked_n":int(len(x)),
        "complete_linked_pct_of_monthly":round(100*len(x)/len(mo),5),
        "countries":sorted([str(v) for v in x[COUNTRY].unique()]),
        "country_n":{str(k):int(v) for k,v in x[COUNTRY].value_counts().sort_index().items()},
        "probability_vector_audit":vector_audit,
        "background_variables":BG_ITEMS,
        "monthly_probability_features":features,
        "weighted_mfa":weighted,
        "unweighted_mfa":unweighted,
        "interpretation_limits":[
            "The Background block uses nominal MCA geometry; the Monthly block uses standardized MAM/ERPS quantitative features.",
            "Each block is normalized by its leading weighted singular value before concatenation so that block size alone does not determine influence.",
            "Complete-case selection may change sample composition; linked and complete-case counts are reported.",
            "MAM expected changes use bin midpoints and are approximations; ERPS is an ordinal distributional uncertainty statistic.",
            "The Background block contains heterogeneous attitudes, decisions and knowledge indicators; its MCA axes are not presumed reflective scales.",
            "This exploratory MFA identifies shared statistical axes only. It does not establish psychological latent factors, measurement invariance, causality or an index.",
            "No respondent-level coordinates, scores, identifiers or predictions are exported."
        ]
    }
    out = ROOT/"outputs"/"psychobusiness_block_balanced_mfa_wave81.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps({"status":report["status"],"n":len(x),"countries":len(report["countries"]),"output":str(out.relative_to(ROOT))}))

if __name__=="__main__":
    main()
