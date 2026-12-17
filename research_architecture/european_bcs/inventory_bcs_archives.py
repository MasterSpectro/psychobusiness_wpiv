#!/usr/bin/env python3
"""Inventory official European Commission BCS ZIP packages without modifying source files."""
from __future__ import annotations
import argparse, hashlib, json, re, zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
import pandas as pd

SUPPORTED={".xlsx",".xls",".xlsm",".csv",".tsv"}
DATE_RE=re.compile(r"^(19|20)\d{2}[-/]?(0[1-9]|1[0-2])?$")

def sha256(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
    return h.hexdigest()

def safe(v):
    if pd.isna(v): return None
    if isinstance(v,(pd.Timestamp,datetime)): return v.isoformat()
    return str(v)[:250]

def sheet_notes(df):
    notes = []
    for row in df.itertuples(index=False, name=None):
        values = [str(value).strip() for value in row if not pd.isna(value) and str(value).strip()]
        if values:
            notes.append(" | ".join(values))
    return notes


def date_candidates(df):
    out={}
    for col in list(df.columns[:2]):
        if pd.api.types.is_numeric_dtype(df[col]):
            continue
        vals=df[col].dropna().astype(str)
        parsed=pd.to_datetime(vals,errors="coerce",yearfirst=True)
        valid=parsed.dropna()
        if len(valid)>=3 and len(valid)/max(len(vals),1)>=0.5:
            out[str(col)]={"n_parseable_sample":int(len(valid)),"sample_min":valid.min().isoformat(),"sample_max":valid.max().isoformat()}
    header=[str(c).strip() for c in df.columns if DATE_RE.match(str(c).strip())]
    if header: out["_date_like_column_headers"]=header[:500]
    return out

def series_coverage(df):
    # Official workbooks store dates in one of the first columns and series in
    # columns named like CONS.EU.TOT.1.BS.M. Detect rather than assume the
    # first column name, because demographic sheets use category codes as headers.
    time_col = None
    parsed_dates = None
    best_ratio = 0.0
    for col in list(df.columns[:3]):
        if pd.api.types.is_numeric_dtype(df[col]):
            continue
        parsed = pd.to_datetime(df[col], errors="coerce")
        ratio = float(parsed.notna().mean()) if len(parsed) else 0.0
        if ratio > best_ratio:
            time_col, parsed_dates, best_ratio = col, parsed, ratio
    if time_col is None or best_ratio < 0.5:
        return {"time_column": None, "time_parse_ratio": best_ratio, "series": []}

    coded_columns = [col for col in df.columns
                     if re.search(r"\.(M|Q)$", str(col).strip())
                     and not str(col).startswith("Unnamed")]
    # Quantitative inflation-estimate workbooks use generic headers such as
    # Mean/Median/Quartile rather than encoded series names. Retain those too.
    candidate_columns = coded_columns or [col for col in df.columns if col != time_col]
    date_months = pd.PeriodIndex(parsed_dates.dropna(), freq="M").unique().sort_values()
    month_steps = [date_months[i].ordinal - date_months[i-1].ordinal
                   for i in range(1, len(date_months))]
    inferred_frequency = "Q" if month_steps and all(step == 3 for step in month_steps) else "M"

    series = []
    for col in candidate_columns:
        code = str(col).strip()
        if code.startswith("Unnamed") and coded_columns:
            continue
        freq = code.rsplit(".", 1)[-1] if code in [str(c).strip() for c in coded_columns] else inferred_frequency
        numeric = pd.to_numeric(df[col], errors="coerce")
        if not numeric.notna().any():
            continue
        valid = parsed_dates.notna() & numeric.notna()
        dates = parsed_dates[valid]
        if dates.empty:
            series.append({"series_code": code, "frequency": freq, "n_observations": 0,
                           "first_observation": None, "last_observation": None,
                           "missing_periods_between_observations": None})
            continue
        periods = pd.PeriodIndex(dates, freq="Q" if freq == "Q" else "M").unique().sort_values()
        expected = int(periods[-1].ordinal - periods[0].ordinal + 1) if len(periods) else 0
        series.append({
            "series_code": code,
            "frequency": freq,
            "n_observations": int(valid.sum()),
            "first_observation": dates.min().isoformat(),
            "last_observation": dates.max().isoformat(),
            "missing_periods_between_observations": max(0, expected - len(periods)),
        })
    return {"time_column": str(time_col), "time_parse_ratio": best_ratio, "series": series}


def inspect(path,member):
    ext=Path(member).suffix.lower()
    rows=[]
    try:
        if ext in {".xlsx",".xls",".xlsm"}:
            book=pd.ExcelFile(path)
            for sheet in book.sheet_names:
                df=pd.read_excel(book,sheet_name=sheet,nrows=1000)
                notes=sheet_notes(df) if sheet.strip().lower() in {"info","index"} else []
                rows.append({"member":member,"sheet":sheet,"rows_inspected_max":int(len(df)),"columns":[str(c) for c in df.columns[:150]],"date_candidates":date_candidates(df),"coverage":series_coverage(df),"notes":notes,"sample":[[safe(v) for v in row] for row in df.head(3).itertuples(index=False,name=None)]})
        elif ext in {".csv",".tsv"}:
            df=pd.read_csv(path,sep="\t" if ext==".tsv" else None,engine="python",nrows=1000,encoding_errors="replace")
            rows.append({"member":member,"sheet":None,"rows_inspected_max":int(len(df)),"columns":[str(c) for c in df.columns[:150]],"date_candidates":date_candidates(df),"coverage":series_coverage(df),"sample":[[safe(v) for v in row] for row in df.head(3).itertuples(index=False,name=None)]})
    except Exception as exc:
        rows.append({"member":member,"inspection_error":f"{type(exc).__name__}: {exc}"})
    return rows

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--raw-dir",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    packages=[]
    for archive in sorted(a.raw_dir.glob("*.zip")):
        rec={"package":archive.stem,"archive":archive.name,"bytes":archive.stat().st_size,"sha256":sha256(archive),"members":[],"tables":[]}
        with zipfile.ZipFile(archive) as zf:
            for info in zf.infolist():
                if info.is_dir(): continue
                rec["members"].append({"name":info.filename,"bytes":info.file_size})
                if Path(info.filename).suffix.lower() in SUPPORTED:
                    target=a.raw_dir/"_inspection"/archive.stem/Path(info.filename).name
                    target.parent.mkdir(parents=True,exist_ok=True)
                    with zf.open(info) as src,target.open("wb") as dst: dst.write(src.read())
                    rec["tables"].extend(inspect(target,info.filename))
        packages.append(rec)
    report={"generated_at_utc":datetime.now(timezone.utc).isoformat(),"source_program":"European Commission Joint Harmonised EU Business and Consumer Surveys","source_page":"https://economy-finance.ec.europa.eu/economic-forecast-and-surveys/business-and-consumer-surveys/download-business-and-consumer-survey-data/time-series_en","packages":packages,"limitations":["Structural inventory only; not a validated analytical dataset.","Date candidates are heuristic and require review against official metadata.","No values are transformed, balanced, seasonally adjusted or imputed.","Observed coverage must be determined from the downloaded source files."]}
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps({"packages":len(packages),"table_objects":sum(len(x["tables"]) for x in packages),"output":str(a.output)}))

if __name__=="__main__": main()
