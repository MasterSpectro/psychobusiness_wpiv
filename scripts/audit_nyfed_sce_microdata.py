#!/usr/bin/env python3
"""Download public NY Fed SCE workbooks and export schema only (never respondent rows)."""
from __future__ import annotations
import hashlib,json,os,tempfile,urllib.request
from datetime import datetime,timezone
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
   candidates=[]
   for row_index,row in enumerate(ws.iter_rows(min_row=1,max_row=20,values_only=True),start=1):
    values=[str(x).strip() if x is not None else None for x in row]
    nonempty=[x for x in values if x]
    text_count=sum(1 for x in nonempty if not x.replace(".","",1).replace("-","",1).isdigit())
    candidates.append({"row_index":row_index,"nonempty_count":len(nonempty),
                       "text_count":text_count,"values":values[:250]})
   header=max(candidates,key=lambda x:(x["text_count"],x["nonempty_count"]))
   sheets.append({"sheet":ws.title,"max_row":ws.max_row,"max_column":ws.max_column,
                  "header_row_index":header["row_index"],"header_nonempty_count":header["nonempty_count"],
                  "headers":header["values"]})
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
