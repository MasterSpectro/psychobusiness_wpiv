# Psychobusiness — leave-one-country-out CCA across waves 73, 76 and 81

**Workflow :** [GitHub Actions run 48596078524](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48596078524)  
**Method:** for each wave and each held-out country, estimate regularized CCA directions on the other ten countries, then test within-country association in the held-out country.  
**Status:** first two cross-block associations transport across countries in all three waves.

## 1. Samples

| Wave | Complete linked records | Countries |
|---|---:|---:|
| 73 | 19 364 | 11 |
| 76 | 19 422 | 11 |
| 81 | 19 272 | 11 |

For every wave, each country is excluded once. Ridge selection and canonical directions use the ten training countries only. The held-out country's marginal means for each block are used only to center its test records; no held-out cross-block covariance enters model estimation.

## 2. Weighted results

| Wave | Component | Median held-out-country correlation | Positive countries | Holm p < 0.05 | Holm p < 0.01 |
|---|---:|---:|---:|---:|---:|
| 73 | 1 | 0,228 | 11/11 | 11/11 | 11/11 |
| 73 | 2 | 0,184 | 11/11 | 10/11 | 10/11 |
| 76 | 1 | 0,231 | 11/11 | 11/11 | 11/11 |
| 76 | 2 | 0,178 | 11/11 | 10/11 | 8/11 |
| 81 | 1 | 0,244 | 11/11 | 11/11 | 10/11 |
| 81 | 2 | 0,179 | 11/11 | 11/11 | 10/11 |

## 3. Unweighted sensitivity

| Wave | Component | Median held-out-country correlation | Positive countries | Holm p < 0.05 |
|---|---:|---:|---:|---:|
| 73 | 1 | 0,226 | 11/11 | 10/11 |
| 73 | 2 | 0,205 | 11/11 | 10/11 |
| 76 | 1 | 0,241 | 11/11 | 11/11 |
| 76 | 2 | 0,164 | 11/11 | 11/11 |
| 81 | 1 | 0,238 | 11/11 | 11/11 |
| 81 | 2 | 0,171 | 11/11 | 11/11 |

The third component remains small and inconsistent; it is not retained as a common bridge.

## 4. Decision

The first two canonical associations are positive in every held-out country in every wave. The first is significant after Holm correction in all eleven countries for each wave under CES weighting. The second is significant in ten or eleven countries depending on wave, and is positive in all countries. The unweighted sensitivity is similar.

Combined with:
- three-partition within-wave test replication;
- temporal replication of the two-dimensional canonical subspace;
- wave-81 leave-one-country-out structure congruence;

the results support two cross-block association patterns that are not merely artifacts of between-country mean differences and that transport across the eleven-country CES setting over waves 73, 76 and 81.

## 5. Interpretation limits

This is a test of transportability of within-country association directions. Held-out-country centering uses that country's marginal block means, so the test is not prospective individual prediction without local calibration. The CCA directions are statistical combinations of heterogeneous observed variables; they are not reflective psychological factors. The knowledge block remains unreliable as a unidimensional scale (KR-20 = 0,462).

**Decision:** two robust statistical bridges can be retained in the Psychobusiness architecture. Their theoretical interpretation, discriminant validity and external replication remain necessary. No general psychological factor, global index or causal claim is authorized.
