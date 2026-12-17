#!/usr/bin/env python3
"""Flatten a Eurostat JSON-stat 2.0 dataset into a long, labelled CSV."""
from __future__ import annotations
import argparse
import csv
import json
from pathlib import Path


def ordered_categories(dimension):
    category = dimension.get("category", {})
    index = category.get("index", {})
    labels = category.get("label", {})
    if isinstance(index, list):
        codes = index
    else:
        codes = [code for code, _ in sorted(index.items(), key=lambda item: item[1])]
    return [(code, labels.get(code, code)) for code in codes]


def linear_coordinates(position, sizes):
    coords = [0] * len(sizes)
    for i in range(len(sizes) - 1, -1, -1):
        coords[i] = position % sizes[i]
        position //= sizes[i]
    return coords


def flatten(payload, output_csv, metadata_path):
    dim_ids = payload["id"]
    sizes = payload["size"]
    dims = payload["dimension"]
    categories = [ordered_categories(dims[dim]) for dim in dim_ids]
    if len(dim_ids) != len(sizes) or len(dim_ids) != len(categories):
        raise ValueError("JSON-stat dimensions, sizes and category lists are inconsistent")

    values = payload.get("value", [])
    if isinstance(values, dict):
        items = ((int(k), v) for k, v in values.items())
    else:
        items = enumerate(values)

    status_map = payload.get("status", {})
    def status_at(i):
        if isinstance(status_map, dict):
            return status_map.get(str(i), "")
        if isinstance(status_map, list) and i < len(status_map):
            return status_map[i] or ""
        return ""

    labels = [dims[d].get("label", d) for d in dim_ids]
    output_csv.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with output_csv.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow([f"{d}_code" for d in dim_ids] + [f"{d}_label" for d in dim_ids] + ["value", "status"])
        for position, value in items:
            if value is None:
                continue
            coords = linear_coordinates(position, sizes)
            codes = [categories[i][coords[i]][0] for i in range(len(dim_ids))]
            names = [categories[i][coords[i]][1] for i in range(len(dim_ids))]
            writer.writerow(codes + names + [value, status_at(position)])
            count += 1

    metadata = {
        "label": payload.get("label"),
        "source": payload.get("source"),
        "updated": payload.get("updated"),
        "version": payload.get("version"),
        "class": payload.get("class"),
        "dimension_order": dim_ids,
        "dimension_sizes": sizes,
        "dimensions": {
            dim_ids[i]: {
                "label": dims[dim_ids[i]].get("label", dim_ids[i]),
                "categories": [{"code": code, "label": label} for code, label in categories[i]],
            } for i in range(len(dim_ids))
        },
        "n_non_missing_observations": count,
        "csv_file": output_csv.name,
    }
    metadata_path.parent.mkdir(parents=True, exist_ok=True)
    metadata_path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")
    if count == 0:
        raise ValueError("No non-missing observations were found in JSON-stat payload")
    return metadata


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output-csv", type=Path, required=True)
    parser.add_argument("--metadata", type=Path, required=True)
    args = parser.parse_args()
    payload = json.loads(args.input.read_text(encoding="utf-8"))
    metadata = flatten(payload, args.output_csv, args.metadata)
    print(json.dumps({
        "dataset": metadata["label"],
        "updated": metadata["updated"],
        "dimensions": metadata["dimension_order"],
        "observations": metadata["n_non_missing_observations"],
        "csv": str(args.output_csv),
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
