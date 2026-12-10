#!/usr/bin/env python3
"""Country heterogeneity audit for Background-to-Monthly wave-81 associations."""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
BG=ROOT/"data"/"raw"/"ecb.CES_data_background.en.csv"
MO=ROOT/"data"/"raw"/"ecb.CES_data_2026_monthly.en.csv"
ID="a0010";COUNTRY="a0020";ROUND="a0030";WEIGHT="wgt";WAVE="81"
ITEMS=["b5020","b5030","b5040","b5050"]
CORRECT={"b5020":"1","b5030":"3","b5040":"2","b5050":"2"}
SKIP={"-888","-999","-777","-666","-555"}
FAMILIES={"price":[f"c1152_{i}" for i in range(1,11)],
 "home_price":[f"c2151_{i}" for i in range(1,11)],
 "income":[f"c3251_{i}" for i in range(1,11)]}
ASC=[10,9,8,7,6,5,4,3,2,1];MID=np.array([-14.,-10.,-6.,-3.,-1.,1.,3.,6.,10.,14.]);ERPS_MAX=2.25
def clean_id(x):
 if pd.isna(x):return pd.NA
 s=str(x).strip()
 try:
  f=float(s)
  if np.isfinite(f) and f.is_integer():return str(int(f))
 except (ValueError,TypeError):pass
 return s
def rank_weighted(v,w):
 x=np.asarray(v,float);w=np.asarray(w,float);order=np.argsort(x,kind="mergesort")
 xs=x[order];ws=w[order];rank=np.empty(len(x),float);cum=0.;i=0;sw=w.sum()
 while i<len(x):
  j=i+1
  while j<len(x) and xs[j]==xs[i]:j+=1
  group=float(ws[i:j].sum());rank[order[i:j]]=(cum+group/2)/sw;cum+=group;i=j
 return rank
def corr(x,y,w):
 rx=rank_weighted(x,w);ry=rank_weighted(y,w);sw=w.sum()
 mx=np.sum(w*rx)/sw;my=np.sum(w*ry)/sw
 dx=rx-mx;dy=ry-my
 vx=np.sum(w*dx*dx)/sw;vy=np.sum(w*dy*dy)/sw
 return float(np.sum(w*dx*dy)/sw/np.sqrt(vx*vy)) if vx>0 and vy>0 else None
def main():
 bg=pd.read_csv(BG,usecols=[ID]+ITEMS+["b4100","b4150"],dtype=str,low_memory=False)
 mo_cols=[ID,COUNTRY,ROUND,WEIGHT]+[c for fam in FAMILIES.values() for c in fam]
 mo=pd.read_csv(MO,usecols=mo_cols,dtype=str,low_memory=False)
 bg[ID]=bg[ID].map(clean_id);mo[ID]=mo[ID].map(clean_id)
 mo[ROUND]=mo[ROUND].astype(str).str.strip();mo=mo.loc[mo[ROUND].eq(WAVE)].copy().reset_index(drop=True)
 bg=bg.drop_duplicates(ID);mo[WEIGHT]=pd.to_numeric(mo[WEIGHT],errors="coerce")
 for fam in FAMILIES:
  mat=mo[[FAMILIES[fam][i-1] for i in ASC]].apply(pd.to_numeric,errors="coerce").to_numpy(float)
  mam=[];erps=[]
  for p in mat:
   if not np.all(np.isfinite(p)) or np.any(p<0) or np.any(p>100) or not np.isclose(p.sum(),100,atol=1e-8,rtol=0):
    mam.append(np.nan);erps.append(np.nan);continue
   q=p/100;mam.append(float(q@MID));cdf=np.cumsum(q)[:-1];erps.append(float(np.sum(cdf*(1-cdf))/ERPS_MAX))
  mo[f"{fam}_mam_mean"]=mam;mo[f"{fam}_erps"]=erps
 d=mo.merge(bg,on=ID,how="inner",validate="one_to_one")
 for v in ITEMS+["b4100","b4150"]:d[v]=d[v].astype("string").str.strip().replace(list(SKIP),pd.NA)
 for v in ITEMS:
  d[f"{v}_correct"]=d[v].eq(CORRECT[v]).astype(float)
  d.loc[d[v].isna(),f"{v}_correct"]=np.nan
 d["knowledge_correct"]=d[[f"{v}_correct" for v in ITEMS]].sum(axis=1,min_count=4)
 outcomes=["price_mam_mean","price_erps","home_price_erps","income_erps"]
 predictors=["knowledge_correct","b4100","b4150"]
 complete=d[outcomes+predictors+[COUNTRY,WEIGHT]].notna().all(axis=1)&(pd.to_numeric(d[WEIGHT],errors="coerce")>0)
 d=d.loc[complete].copy().reset_index(drop=True);d[WEIGHT]=pd.to_numeric(d[WEIGHT],errors="coerce")
 results=[]
 for country,g in d.groupby(COUNTRY):
  w=g[WEIGHT].to_numpy(float)
  row={"country":str(country),"n":int(len(g)),"weight_sum":round(float(w.sum()),3),"correlations":{}}
  for pred in predictors:
   row["correlations"][pred]={y:round(corr(pd.to_numeric(g[pred]).to_numpy(float),pd.to_numeric(g[y]).to_numpy(float),w),6) for y in outcomes}
  results.append(row)
 pooled={"n":int(len(d)),"weight_sum":round(float(d[WEIGHT].sum()),3),"correlations":{}}
 for pred in predictors:
  pooled["correlations"][pred]={y:round(corr(pd.to_numeric(d[pred]).to_numpy(float),pd.to_numeric(d[y]).to_numpy(float),d[WEIGHT].to_numpy(float)),6) for y in outcomes}
 ranges={}
 for pred in predictors:
  ranges[pred]={}
  for y in outcomes:
   vals=[r["correlations"][pred][y] for r in results if r["correlations"][pred][y] is not None]
   ranges[pred][y]={"min":round(float(min(vals)),6),"max":round(float(max(vals)),6),"positive_countries":sum(v>0 for v in vals),"negative_countries":sum(v<0 for v in vals)}
 report={"status":"cross_block_country_heterogeneity","wave":81,"n":len(d),"countries":results,
  "pooled_weighted_rank_correlations":pooled,"country_ranges":ranges,
  "guardrails":[
   "These are within-country weighted rank correlations, not causal effects.",
   "The four-item financial-knowledge correct count is descriptive and has previously shown low internal consistency.",
   "ERPS is ordinal and nonparametric; MAM means remain approximate.",
   "No country-level significance claims are made because this diagnostic reports correlations and does not fully model survey design."
  ]}
 out=ROOT/"outputs"/"psychobusiness_cross_block_country_heterogeneity.json";out.parent.mkdir(exist_ok=True)
 out.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
 print(json.dumps({"status":report["status"],"n":len(d),"countries":len(results),"output":str(out.relative_to(ROOT))}))
if __name__=="__main__":main()
