# Institutional trust block — temporal replication across waves 74, 77 and 80

**Workflow:** [GitHub Actions run 48579097119](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48579097119)  
**Artifact:** `psychobusiness-trust-temporal-replication`  
**Method:** separate weighted midrank Spearman correlation matrices and PCA fits for the five 0–10 trust ratings.

## Sample and DK treatment

| Wave | Raw N | Complete N | Complete % | At least one DK | Standardized alpha | PC1 variance |
|---|---:|---:|---:|---:|---:|---:|
| 74 | 19,518 | 18,911 | 96.89% | 607 | 0.9396 | 80.66% |
| 77 | 19,514 | 18,916 | 96.94% | 598 | 0.9392 | 80.56% |
| 80 | 19,268 | 18,679 | 96.94% | 589 | 0.9406 | 80.91% |

Explicit `-999` (“Do not know”) counts by item:

| Item | Wave 74 | Wave 77 | Wave 80 |
|---|---:|---:|---:|
| ECB | 387 | 362 | 380 |
| European Commission | 419 | 380 | 381 |
| European Parliament | 341 | 316 | 316 |
| United Nations | 377 | 363 | 360 |
| National Central Bank | 360 | 327 | 328 |

Item-level counts overlap; the unique respondent count with at least one DK is shown separately in the table above.

## Temporal replication

Wave 80 is the reference. Comparing the ten unique off-diagonal entries of the weighted Spearman correlation matrices:

| Comparison with wave 80 | Correlation-matrix profile r | Mean absolute pairwise correlation difference | PC1 contribution-profile r |
|---|---:|---:|---:|
| Wave 74 | 0.9923 | 0.0066 | 0.9913 |
| Wave 77 | 0.9970 | 0.0060 | 0.9973 |

The same five items contribute similarly to the dominant component in all waves:
- ECB: 20.72%–20.95%.
- European Commission: 21.45%–21.55%.
- European Parliament: 21.21%–21.30%.
- United Nations: 17.53%–17.90%.
- National Central Bank: 18.44%–18.79%.

Standardized alpha remains between 0.9392 and 0.9406, and PC1 explains 80.56%–80.91% of rank-score variance.

## Decision

The institutional-trust block passes a **descriptive temporal replication check** across all three waves in which it is fielded. The weighted correlation structure, item contributions and internal-consistency diagnostic are remarkably similar.

This is not formal longitudinal measurement invariance: the CES panel may include recurring respondents, and the analysis does not test equality of thresholds or loadings under an ordinal CFA/IRT model. The high alpha may also indicate item redundancy. Keep the trust block as a separate, empirically coherent observed block pending formal ordinal validation.

No individual-level scores or respondent records are exported.
