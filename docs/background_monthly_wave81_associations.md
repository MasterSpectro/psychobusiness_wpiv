# Background × Monthly wave 81 — cross-block association pilot

**Workflow:** [GitHub Actions run 48581165966](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48581165966)  
**Artifact:** `psychobusiness-background-monthly-wave81-associations`  
**Method:** respondent-level linkage, six weighted least-squares models with country fixed effects, HC3 robust standard errors, blockwise partial R² and a country-stratified 70/30 holdout.

## 1. Linkage and analysis sample

- Background file: 169,785 unique respondent IDs.
- Monthly wave 81: 20,035 records.
- Linked IDs: 20,035 (all wave-81 respondents matched to Background).
- Complete model sample: **19,272 (96.19%)**, covering all 11 countries.
- The same complete-case sample is used for all six outcomes.

Background predictors are treated categorically: financial decision control (`b4010`), planning horizon (`b4020`), risk attitude (`b4050`), generalized trust (`b4100`), perceived inequality (`b4150`), self-assessed financial knowledge (`b5010`), objective correct-answer count and explicit “Do not know” count across the four knowledge questions.

Monthly outcomes are the three MAM expected-change approximations (prices, home prices, income) and the three ERPS uncertainty features from the 10-bin probability vectors.

## 2. Weighted model fit

All models include country fixed effects and CES monthly blended weights. HC3 heteroskedasticity-robust standard errors are reported in the machine-readable artifact.

| Outcome | Weighted in-sample R² |
|---|---:|
| Price expected change (MAM) | 6.95% |
| Price uncertainty (ERPS) | 6.08% |
| Home-price expected change (MAM) | 6.13% |
| Home-price uncertainty (ERPS) | 5.25% |
| Income expected change (MAM) | 3.41% |
| Income uncertainty (ERPS) | 5.63% |

The overall explanatory power is modest. These models detect associations, not a high-accuracy individual prediction system.

## 3. Conditional contribution of predictor blocks

Partial R² measures the reduction in explanatory fit when a predictor block is removed from the full model, conditional on the other blocks and country fixed effects.

| Outcome | Trust + inequality | Financial knowledge | Risk attitude | Planning horizon | Decision control |
|---|---:|---:|---:|---:|---:|
| Price expected change | 2.70% | 0.99% | 0.10% | 0.15% | 0.23% |
| Price uncertainty | 0.37% | 2.99% | 0.26% | 0.20% | 0.13% |
| Home-price expected change | 0.72% | 0.15% | 0.04% | 0.05% | 0.01% |
| Home-price uncertainty | 0.43% | 2.57% | 0.18% | 0.15% | 0.10% |
| Income expected change | 0.45% | 0.31% | 0.23% | 0.02% | 0.10% |
| Income uncertainty | 0.40% | 2.69% | 0.19% | 0.16% | 0.08% |

The pattern is differentiated:
- The combined trust/inequality block contributes most to the price expected-change model.
- The financial-knowledge block contributes most to all three uncertainty (ERPS) models.
- Risk attitude, planning horizon and decision control add comparatively little conditional explanatory information in this specification.

The financial-knowledge predictor is a four-item correct-answer count plus a separate DK count and self-assessment category. The earlier KR-20 of 0.462 means this count must remain a descriptive predictor, not a validated unidimensional scale.

## 4. Country-stratified holdout

A reproducible 70/30 split stratified by country (seed 20261210) was used. The training sample contains 13,491 respondents and the holdout sample 5,781.

| Outcome | Train weighted R² | Holdout weighted R² |
|---|---:|---:|
| Price expected change | 6.98% | 6.22% |
| Price uncertainty | 6.06% | 5.36% |
| Home-price expected change | 6.53% | 4.28% |
| Home-price uncertainty | 5.21% | 4.75% |
| Income expected change | 3.65% | 2.15% |
| Income uncertainty | 5.89% | 4.25% |

All six holdout R² values remain positive, although they are lower than the training fit. This is encouraging evidence that the observed cross-block associations are not solely in-sample artefacts. It is only an internal random holdout within the same survey wave and countries, not temporal or external validation.

## 5. Interpretation and limits

1. The analysis provides an initial empirical bridge between Background behavioural/attitudinal information and contemporaneous economic expectations.
2. Different Background blocks relate to different expectation outcomes: knowledge is more informative for subjective uncertainty, while generalized trust and perceived inequality are more informative for price-level expectations in this specification.
3. The effect sizes are modest and the holdout performance is limited. The current predictor set does not support an individual-level Psychobusiness prediction product.
4. These are conditional associations, not causal effects. The model is cross-sectional and cannot establish that the Background characteristics cause expectations.
5. The MAM expected-change features remain approximations for open-ended probability bins. ERPS is the more robust uncertainty feature.
6. HC3 standard errors are heteroskedasticity-robust but are not a complete design-based variance estimator for the CES sample design.
7. Financial knowledge remains a descriptive four-item count with low internal consistency; it must not be treated as a validated scale.

## Decision

**Pass an initial cross-block association and internal holdout gate, but not a predictive-validity gate.** The results support the central Psychobusiness research idea that economic expectations contain measurable associations with respondents' financial knowledge, trust, inequality perceptions and decision context. The next validation should test country heterogeneity and temporal replication, then compare a more parsimonious predictor specification on a later wave. Do not create a composite index or individual prediction score from this result.

Only aggregate model diagnostics are exported; no respondent-level fitted values or scores are released.
