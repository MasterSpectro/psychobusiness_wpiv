#!/usr/bin/env python3
"""Export complete wave-81 CCA structure correlations and bootstrap intervals."""
from __future__ import annotations
import argparse,json
from pathlib import Path

def fmt(x):
    if x is None: return "—"
    return f"{float(x):.3f}"

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--input",default="outputs/psychobusiness_cca_bootstrap_wave81.json")
    ap.add_argument("--output",default="docs/psychobusiness_cca_wave81_full_loadings.md")
    args=ap.parse_args()
    d=json.loads(Path(args.input).read_text(encoding="utf-8"))
    lines=[
      "# Complete CCA structure correlations — CES wave 81",
      "",
      f"**Sample:** {d['complete_linked_n']:,} complete linked observations across {len(d['countries'])} countries ({', '.join(d['countries'])}).",
      f"**Reference split:** 70/30 country-stratified respondent split; seed {d['outer_split_seed']}. **Bootstrap:** {d['bootstrap_replicates_requested']} country-stratified respondent resamples; seed {d['seed']}; successful/failed: {d['results']['weighted_WGT']['successful_replicates']}/{d['results']['weighted_WGT']['failed_replicates']}.",
      "**Interpretation:** entries are held-out structure correlations (correlations between observed features and canonical variates), not canonical weights. Bootstrap intervals are percentile 95% intervals. These are exploratory multivariate associations, not validated latent psychological scales.",
      "",
      "## Held-out canonical correlations",
      "",
      "| Weighting | Component | Test correlation | Bootstrap median | 2.5th percentile | 97.5th percentile | Positive fraction |",
      "|---|---:|---:|---:|---:|---:|---:|"
    ]
    for key,label in [("weighted_WGT","WGT weighted"),("unweighted","Unweighted")]:
        for x in d["results"][key]["test_component_uncertainty"]:
            ci=x["bootstrap_95_percentile_interval"]
            lines.append(f"| {label} | {x['component']} | {fmt(x['outer_test_correlation'])} | {fmt(ci['median'])} | {fmt(ci['percentile_2_5'])} | {fmt(ci['percentile_97_5'])} | {fmt(x['bootstrap_positive_fraction'])} |")
    for key,label in [("weighted_WGT","WGT weighted"),("unweighted","Unweighted")]:
        result=d["results"][key]
        lines += ["",f"## {label}: regularization stability","",
          f"Base selected ridge penalty: **{result['base_selected_ridge']}**.",
          "",
          "| Ridge penalty | Bootstrap selections |","|---:|---:|"]
        for penalty,count in sorted(result["bootstrap_selected_ridge_frequency"].items(),key=lambda x:float(x[0])):
            lines.append(f"| {penalty} | {count} |")
        for comp in (1,2):
            lines += ["",f"## {label}: component {comp}",""]
            for block,block_label in [("background","Background categorical features"),("monthly_probability","Monthly probabilistic features")]:
                rows=[x for x in result["structure_uncertainty_first_two_components"][block] if x["component"]==comp]
                rows.sort(key=lambda x:abs(float(x["reference_test_structure"])),reverse=True)
                lines += [f"### {block_label}","",
                  "| Feature | Test structure correlation | Bootstrap median | 2.5th percentile | 97.5th percentile | Same-sign fraction |",
                  "|---|---:|---:|---:|---:|---:|"]
                for x in rows:
                    ci=x["bootstrap_95_percentile_interval"]
                    lines.append(f"| {x['feature']} | {fmt(x['reference_test_structure'])} | {fmt(ci['median'])} | {fmt(ci['percentile_2_5'])} | {fmt(ci['percentile_97_5'])} | {fmt(x['same_sign_fraction'])} |")
    lines += ["","## Scope and limitations","",
      "- The table reports every feature-level structure correlation retained by the wave-81 bootstrap, for both WGT-weighted and unweighted analyses.",
      "- A high same-sign fraction indicates sign stability under the specified country-stratified respondent resampling; it is not a test of causal direction or construct validity.",
      "- The component orientation is fixed to the reference held-out solution; signs are therefore comparable within this export.",
      "- No respondent-level identifiers or row-level microdata are included.",""]
    out=Path(args.output);out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text("\n".join(lines),encoding="utf-8")
    print(f"Wrote {out} ({len(lines)} lines)")
if __name__=="__main__":main()
