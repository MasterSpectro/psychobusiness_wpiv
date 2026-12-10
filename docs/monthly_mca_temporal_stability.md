# Monthly CES MCA — temporal stability across waves 73, 76, 79, 80 and 81

**Workflow:** [GitHub Actions run 48576751756](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48576751756)  
**Artifact:** `psychobusiness-monthly-mca-temporal-stability`  
**Method:** separate weighted nominal MCA fits for the same 13 qualitative variables in each wave, using the CES blended weights. Wave 81 is the reference profile.

## Sample and coverage

| Wave | Raw observations | Complete cases | Countries | Categories | First-five cumulative inertia |
|---|---:|---:|---:|---:|---:|
| 73 | 20,068 | 20,068 (100%) | 11 | 60 | 31.23% |
| 76 | 20,111 | 20,111 (100%) | 11 | 60 | 30.37% |
| 79 | 19,315 | 19,315 (100%) | 11 | 60 | 31.19% |
| 80 | 19,268 | 19,268 (100%) | 11 | 60 | 30.94% |
| 81 | 20,035 | 20,035 (100%) | 11 | 60 | 30.77% |

The 13-variable block has identical observed category counts (60) in all five waves. Every wave has complete data on these selected fields and all 11 countries. No explicit `-999` unknown responses occur in this selected block in any of the five waves. Thus unknown-response sensitivity cannot be tested with this block/wave set.

## Temporal profile stability

Correlations between wave-81 and earlier-wave variable-contribution profiles, with same-numbered axes, are:

| Reference comparison | Dim 1 | Dim 2 | Dim 3 | Dim 4 | Dim 5 |
|---|---:|---:|---:|---:|---:|
| Wave 73 vs 81 | 0.998 | 0.984 | 0.979 | 0.914 | 0.996 |
| Wave 76 vs 81 | 0.974 | 0.980 | 0.983 | 0.973 | 0.986 |
| Wave 79 vs 81 | 0.997 | 0.991 | 0.992 | 0.970 | 0.996 |
| Wave 80 vs 81 | 0.998 | 0.995 | 0.972 | 0.926 | 0.994 |

The optimal one-to-one axis matching returns the same axis order for all five dimensions in all four comparisons. The lowest same-axis correlation is 0.914 (Dimension 4, wave 73 vs 81); all other comparisons are at least 0.926. This is strong descriptive temporal stability of the 13-variable contribution structure over the five tested waves.

## Category-frequency audit

Only one variable-category cell falls below 1% in any wave: `c1010=4` (“Prices went down a little”), at 0.88% in wave 76 and 0.99% in wave 81. It should be monitored because rare categories can have disproportionate influence in MCA. No other category in the 13-variable block falls below 1% in the audited waves.

## Interpretation and limits

1. The 13-variable Monthly qualitative block has a highly reproducible contribution profile across waves 73, 76, 79, 80 and 81.
2. The first-five cumulative inertia remains narrowly between 30.37% and 31.23%; the observed structure is not driven by one wave.
3. This is temporal replication of a descriptive MCA map, not formal longitudinal measurement invariance. The CES is a panel and respondents may recur across waves; wave fits are not independent samples.
4. The nominal MCA ignores the natural ordering of several response scales. Ordinal sensitivity remains necessary.
5. The analysis does not validate named psychological constructs, a score, clusters or causal interpretation.

## Decision

**Pass the temporal reproducibility gate for this specific 13-variable Monthly qualitative block**, subject to ordinal-method sensitivity, rare-category monitoring and later cross-country measurement-invariance testing. Keep the block as a stable empirical description, not yet as a validated Psychobusiness scale.

No respondent-level coordinates, scores or records are exported.
