import argparse
import csv
import datetime
import hashlib
import json
import math
import pathlib
import sys


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def load_simple_yaml(path):
    # Minimal scalar reader for the current flat study configuration.
    output = {}
    for line in pathlib.Path(path).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or line.startswith("-"):
            continue
        if ":" in line:
            key, value = line.split(":", 1)
            output[key.strip()] = value.strip().strip('"\'')
    return output


def _dataset_role(path):
    name = pathlib.Path(path).name.lower()
    if "_monthly" in name:
        return "monthly"
    if "_quarterly" in name:
        return "quarterly"
    if "background" in name:
        return "background"
    if "context" in name:
        return "context"
    return "other"


def audit_csv(path, *, target_country="FR", minimum_c1152_wave=31):
    """Audit source CSVs without conflating monthly, quarterly and background data."""
    role = _dataset_role(path)
    result = {
        "file": str(path),
        "dataset_role": role,
        "rows": 0,
        "country_rows": 0,
        "waves": {},
        "columns": [],
        "missing_required": [],
        "missing_c1152_columns": [],
        "c1150_nonempty_country_rows": 0,
        "c1152_nonempty_before_scope": 0,
        "c1152_nonempty_in_scope": 0,
        "c1152_complete_vectors_in_scope": 0,
        "c1152_missing_vectors_in_scope": 0,
        "c1152_invalid_vectors_in_scope": 0,
        "c1152_sum_not_100_in_scope": 0,
        "c1152_out_of_range_in_scope": 0,
        "invalid_wave_country_rows": 0,
        "minimum_c1152_wave": minimum_c1152_wave,
        "c1152_scope_applied": role == "monthly",
    }
    with open(path, newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        result["columns"] = reader.fieldnames or []
        lower = {column.lower(): column for column in result["columns"]}
        for required in ("a0010", "a0020", "a0030"):
            if required not in lower:
                result["missing_required"].append(required)
        p8 = [lower.get("c1150_" + str(index)) for index in range(1, 9)]
        p10 = [lower.get("c1152_" + str(index)) for index in range(1, 11)]
        if role == "monthly":
            result["missing_c1152_columns"] = [
                "c1152_" + str(index) for index, column in enumerate(p10, start=1)
                if column is None
            ]
        for row in reader:
            result["rows"] += 1
            country = row.get(lower.get("a0020", "a0020"), "")
            if country != target_country:
                continue
            result["country_rows"] += 1
            wave_raw = row.get(lower.get("a0030", "a0030"), "")
            try:
                wave = int(str(wave_raw).strip())
            except (TypeError, ValueError, OverflowError):
                result["invalid_wave_country_rows"] += 1
                wave = None
            if wave is not None:
                key = str(wave)
                result["waves"][key] = result["waves"].get(key, 0) + 1

            if any(column and row.get(column, "") not in ("", None) for column in p8):
                result["c1150_nonempty_country_rows"] += 1

            if role != "monthly":
                continue
            c1152_values = [row.get(column, "") if column else "" for column in p10]
            any_c1152 = any(value not in ("", None) for value in c1152_values)
            if any_c1152:
                result["c1152_nonempty_before_scope"] += 1
            if wave is None or wave < minimum_c1152_wave:
                continue
            if not any_c1152:
                result["c1152_missing_vectors_in_scope"] += 1
                continue
            result["c1152_nonempty_in_scope"] += 1
            if any(value in ("", None) for value in c1152_values):
                result["c1152_missing_vectors_in_scope"] += 1
                result["c1152_invalid_vectors_in_scope"] += 1
                continue
            try:
                values = [float(value) for value in c1152_values]
            except (TypeError, ValueError, OverflowError):
                result["c1152_invalid_vectors_in_scope"] += 1
                continue
            if any(not math.isfinite(value) or value < 0 or value > 100 for value in values):
                result["c1152_out_of_range_in_scope"] += 1
                result["c1152_invalid_vectors_in_scope"] += 1
            elif abs(sum(values) - 100.0) > 0.02:
                result["c1152_sum_not_100_in_scope"] += 1
                result["c1152_invalid_vectors_in_scope"] += 1
            else:
                result["c1152_complete_vectors_in_scope"] += 1
    return result


def run(config_path):
    root = pathlib.Path(__file__).resolve().parents[1]
    cfg = load_simple_yaml(config_path)
    var = load_simple_yaml(root / "config" / "variables.yml")
    raw = root / cfg.get("raw_dir", "data/raw")
    output = root / cfg.get("output_dir", "outputs") / datetime.datetime.now(
        datetime.timezone.utc
    ).strftime("%Y%m%dT%H%M%SZ")
    output.mkdir(parents=True, exist_ok=True)
    files = sorted(path for path in raw.rglob("*") if path.is_file()) if raw.exists() else []
    manifest = {
        "status": "blocked",
        "stage": "source_inventory_and_csv_audit",
        "model_estimation_performed": False,
        "reason": None,
        "run_root": str(output),
        "files": [],
        "config": cfg,
        "variables": var,
        "audits": [],
    }
    for path in files:
        manifest["files"].append({
            "path": str(path.relative_to(root)),
            "sha256": sha256(path),
            "bytes": path.stat().st_size,
        })
        if path.suffix.lower() == ".csv":
            manifest["audits"].append(audit_csv(path))

    csv_audits = manifest["audits"]
    monthly_audits = [audit for audit in csv_audits if audit["dataset_role"] == "monthly"]
    if not files:
        manifest["reason"] = "Aucun fichier dans data/raw/."
    elif not monthly_audits:
        manifest["reason"] = "Aucun fichier CSV mensuel identifiable pour l'audit C1152."
    else:
        manifest["reason"] = (
            "Inventaire et audit CSV exécutés. L'ingestion normalisée, la construction "
            "des caractéristiques, l'assemblage temporel, les modèles M0-M3 et la "
            "validation prédictive ne sont pas encore exécutés."
        )
        manifest["instrument_scope"] = "C1152_monthly_wave_31_onward_only"
        manifest["monthly_c1152_totals"] = {
            key: sum(audit[key] for audit in monthly_audits)
            for key in (
                "rows", "country_rows", "c1152_nonempty_before_scope",
                "c1152_nonempty_in_scope", "c1152_complete_vectors_in_scope",
                "c1152_missing_vectors_in_scope", "c1152_invalid_vectors_in_scope",
                "c1152_sum_not_100_in_scope", "c1152_out_of_range_in_scope",
                "invalid_wave_country_rows",
            )
        }
        manifest["quarterly_and_background_excluded_from_c1152_monthly_pool"] = True
    (output / "manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    (output / "run_status.txt").write_text(
        manifest["status"] + "\n" + str(manifest["reason"]) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(manifest, ensure_ascii=False, indent=2))
    return 0 if manifest["status"] == "ready_for_full_pipeline" else 2


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True)
    parser.add_argument("command", choices=["run", "audit"])
    arguments = parser.parse_args()
    sys.exit(run(arguments.config))
