#!/usr/bin/env python3
"""Download public NY Fed SCE workbooks and export schema only (never respondent rows)."""
from __future__ import annotations
import hashlib,json,os,tempfile,urllib.request\nfrom datetime import datetime,timezone
from pathlib import Path
from openpyxl import load_workbook

URLS={
 "latest":"https://www.newyorkfed.org/medialibrary/interactives/sce/sce/downloads/data/frbny-sce-public-microdata-latest.xlsx",
 "archive_2020_2024":"https://www.newyorkfed.org/medialibrary/interactives/sce/sce/downloads/data/frbny-sce-public-microdata-20-24.xlsx"
}
OUT=Path("outputs/nyfed_sce_schema.json")
def inspect(name,url):
 req=urllib.request.Request(url,headers={"User-Agent":"Psychobusiness-reproducible-research/1.0"})
 with urllib.request.urlopen(req,timeout=180) as response:
  raw=response.read()
 digest=hashlib.sha256(raw).hexdigest()
 with tempfile.NamedTemporaryFile(suffix=".xlsx") as tmp:
  tmp.write(raw);tmp.flush()
  wb=load_workbook(tmp.name,read_only=True,data_only=True)
  sheets=[]
  for ws in wb.worksheets:
   row=next(ws.iter_rows(min_row=1,max_row=1,values_only=True),())
   headers=[str(x).strip() if x is not None else None for x in row]
   sheets.append({"sheet":ws.title,"max_row":ws.max_row,"max_column":ws.max_column,
                  "headers":headers[:250]})
  wb.close()
 return {"source":name,"url":url,"bytes":len(raw),"sha256":digest,"sheets":sheets}
def main():
 results=[]
 for name,url in URLS.items():
  try:results.append(inspect(name,url))
  except Exception as exc:results.append({"source":name,"url":url,"error":repr(exc)})
 OUT.parent.mkdir(exist_ok=True)
 OUT.write_text(json.dumps({"status":"schema_only_audit","downloaded_at_utc":datetime.now(timezone.utc).isoformat(),"sources":results,
   "privacy":"No respondent-level rows or values are exported."},indent=2),encoding="utf-8")
 print(json.dumps({"status":"schema_only_audit","sources":[{"source":x["source"],"error":x.get("error"),"sheets":len(x.get("sheets",[]))} for x in results]}))
if __name__=="__main__":main()
