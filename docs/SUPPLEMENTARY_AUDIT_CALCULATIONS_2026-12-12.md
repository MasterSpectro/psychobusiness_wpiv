# Supplementary audit calculations — 12 December 2026

This note reports calculations performed locally from the already-existing, successfully generated aggregate artifacts. It does not claim access to or re-estimation of private respondent-level CES microdata.

## 1. CCA ridge-grid tuning sensitivity (wave 81)

Source artifact: `psychobusiness_regularized_cca_wave81.json`, run 48595219038. Three respondent-level 70/30 outer splits, 11 countries, 19,272 complete linked records. For each split, the artifact stores inner-validation first canonical correlations for six ridge penalties.

Across the three inner-validation splits, the descriptive mean first-component validation correlations were:

| Ridge λ | Weighted mean r | Unweighted mean r |
|---:|---:|---:|
| 0.01 | 0.2125 | 0.2462 |
| 0.03 | 0.2127 | 0.2462 |
| 0.10 | 0.2134 | 0.2462 |
| 0.30 | 0.2144 | 0.2457 |
| 1.00 | 0.2145 | 0.2421 |
| 3.00 | 0.2120 | 0.2350 |

The selected penalties varied across the three splits: weighted λ = 3.0, 0.01 and 1.0; unweighted λ = 0.3, 0.01 and 0.1. The small differences among λ = 0.01–0.3 are consistent with a relatively flat inner-validation objective in this range, while stronger penalties reduce unweighted validation correlation more visibly. The selected outer-test first-component correlations remain those reported in the primary analysis (weighted: 0.2579, 0.2594, 0.2332; unweighted: 0.2898, 0.2716, 0.2825).

**Limit:** the artifact does not store outer-test predictions/correlations for every candidate λ. The table is a descriptive aggregation of inner-validation scores, not a full held-out penalty-by-penalty comparison. A2.1 is therefore improved but remains only partially closed.

## 2. Excluding-France country-level meta-analysis (supplementary, not pooled re-estimation)

Source artifact: `cross_country_estimation.json`. I extracted the already-estimated country-specific coefficients and standard errors, excluded France, and computed inverse-variance fixed-effect and DerSimonian–Laird random-effects meta-analyses. The random-effects estimates below are supplementary summaries of country-specific estimates. They are **not** the original pooled country × wave fixed-effects regression re-estimated without France; they do not close A1.1.

| Cohort | Outcome coefficient | k | Random-effects β | SE | 95% CI | p | I² |
|---|---|---:|---:|---:|---:|---:|---:|
| Six-country | H1: U_it (M2) | 5 | −0.3484 | 0.0983 | [−0.5412, −0.1556] | 0.0004 | 3.5% |
| Eleven-country | H1: U_it (M2) | 10 | −0.2519 | 0.1232 | [−0.4932, −0.0105] | 0.0409 | 25.1% |
| Six-country | H2: D_loo (M3) | 5 | −0.0038 | 0.0115 | [−0.0263, 0.0187] | 0.7406 | 0% |
| Eleven-country | H2: D_loo (M3) | 10 | −0.0004 | 0.0109 | [−0.0217, 0.0210] | 0.9739 | 0% |

Interpretation is deliberately limited: country-level meta-analysis excluding France retains a negative H1 association, with uncertainty greater in the eleven-country cohort; it does not establish causality or reproduce the pooled estimand. H2 remains null in both summaries.

## 3. Remaining blocked analyses

- **A1.1 exact pooled leave-France-out regression:** requires re-estimating the original pooled country × wave FE model on row-level data after removing France. The country-level meta-analysis above is not a substitute.
- **A1.2 endpoint exclusion:** requires re-estimating the French panel after excluding the recorded −100/+100 endpoints and reporting exclusions plus the matched-sample comparison. No such model output is present in the inspected artifacts.
- **A2.2 SCE total-score uncertainty:** requires respondent-level score and weight data with the intended sampling/bootstrap design. Existing SCE artifact intervals concern score–dispersion correlations, not the total-score mean.

## 4. Reproducibility

Calculations use only the exact stored country coefficients/standard errors and CCA inner-validation values. No synthetic observations, inferred respondent records or unreported estimates were created. The source artifacts and their run identifiers are retained in the repository audit trail.
