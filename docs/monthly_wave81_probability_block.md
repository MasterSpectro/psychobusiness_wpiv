# Monthly CES wave 81 — probabilistic expectation block

**Workflow:** [GitHub Actions run 48579908058](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48579908058)  
**Artifact:** `psychobusiness-monthly-wave81-probability-block`  
**Method:** strict 10-bin vector validation followed by an explicitly labelled bin-midpoint/uniform-within-bin feature approximation and weighted PCA.

## 1. Eligibility and data quality

Wave 81 contains 20,035 records. All three 10-bin vectors are complete at the raw-cell level, but not every vector satisfies the probability rules.

| Family | Complete vectors | Sum 100 and components 0–100 | Eligible after excluding exactly two non-adjacent bins |
|---|---:|---:|---:|
| General prices (`c1152`) | 20,035 | 19,689 (98.27%) | 19,570 (97.68%) |
| Home prices (`c2151`) | 20,035 | 19,819 (98.92%) | 19,701 (98.33%) |
| Household income (`c3251`) | 20,035 | 19,842 (99.04%) | 19,670 (98.18%) |

Exactly-two-non-adjacent-bin vectors excluded: 124 price, 119 home-price and 174 income. No all-zero vectors were found in these three families in wave 81. The intersection eligible for all three families is **19,327 respondents (96.47%)**, across all 11 countries.

The strict vector conditions follow the ECB guide: probabilities must sum to 100, and cases with exactly two selected non-adjacent bins are not fitted. The guide uses isosceles triangular distributions for one or two adjacent selected bins and a four-parameter generalized beta distribution for three or more selected bins. See the [ECB March 2026 aggregate-statistics guide, sections 3.3 and technical appendix](https://www.ecb.europa.eu/stats/ecb_surveys/consumer_exp_survey/shared/pdf/CES_aggregate_statistics_guide.en.pdf).

## 2. Derived features — alternative approximation, not ECB official moments

For this first multivariate pilot, each 10-bin vector is converted into four transparent respondent-level summaries:
- expected change: probability-weighted bin midpoint;
- standard deviation: midpoint dispersion plus a within-bin uniform variance term;
- interquartile range: 25th–75th percentile under a piecewise-uniform within-bin assumption;
- normalized Shannon entropy of the ten probability shares.

The bin midpoints are `-14, -10, -6, -3, -1, 1, 3, 6, 10, 14`; widths are `4, 4, 4, 2, 2, 2, 2, 4, 4, 4`. The outer-bin width of four follows the ECB guide's support convention for open-ended bins. These are **bin-based approximations**, not the ECB's fitted triangular/generalized-beta means or IQRs. The distinction is deliberate: this pilot tests whether the three subjective distributions contain a stable multivariate pattern without pretending to reproduce the ECB's official fitting algorithm.

## 3. Weighted PCA on the 12 derived features

The 12 features comprise mean, SD, IQR and entropy for each of the three expectation families. The weighted correlation PCA uses the CES blended weights.

| Component | Eigenvalue | Explained variance | Cumulative |
|---|---:|---:|---:|
| PC1 | 7.3802 | 61.50% | 61.50% |
| PC2 | 1.3543 | 11.29% | 72.79% |
| PC3 | 1.0212 | 8.51% | 81.30% |
| PC4 | 0.6205 | 5.17% | 86.47% |
| PC5 | 0.5434 | 4.53% | 91.00% |

### Contribution pattern

- **PC1 — common dispersion/uncertainty pattern:** SD, IQR and entropy features contribute broadly across prices, home prices and income. The largest contributions are home-price SD (12.26%), income SD (11.83%), price SD (11.80%), home-price IQR (11.05%) and income IQR (10.65%).
- **PC2 — price and home-price expected changes:** home-price mean contributes 50.70%, price mean 41.99%.
- **PC3 — income expected change:** income mean contributes 85.87%, with price mean contributing 11.25%.
- **PC4 — another contrast among expected-change means:** home-price mean contributes 48.11%, price mean 39.42%.
- **PC5 — residual uncertainty/dispersion contrasts:** the largest contributions come from home-price entropy (26.54%), price entropy (17.22%), income entropy (14.29%), income IQR (13.51%) and price IQR (13.01%).

No psychological names are assigned. These are derived economic-expectation features, not a psychological scale.

## 4. Robustness

- Unweighted PCA gives a very similar first-five cumulative variance (90.93% vs 91.00% weighted).
- Weighted versus unweighted feature-contribution profile correlations are 0.99998, 0.99987, 0.99999, 0.99913 and 0.96159 across PCs 1–5.
- Country-stratified split halves (N=9,661 and 9,666) explain 91.23% and 90.79% cumulatively in the first five PCs.
- Split-half contribution-profile correlations range from 0.9447 to 0.9999 across the five PCs.

## 5. Interpretation and limits

1. The strongest empirical pattern is a common dispersion/uncertainty block across the three expectation topics.
2. Expected price and home-price changes share a prominent contrast, while expected income change has a more distinct component.
3. The 12 features are derived from only three probability vectors and are not independent measurements. The first component may partly reflect the deliberate use of several related dispersion summaries (SD, IQR and entropy).
4. The bin-midpoint/uniform approximation is not the ECB's official distribution fit. A follow-up should implement the official triangular/generalized-beta procedure and compare the resulting means and IQRs with these approximate features.
5. The PCA does not establish psychological constructs, individual-level reliability, causality or a final index.

## Decision

Retain this as a promising exploratory probability block. It passes an initial strict-validity and split-half stability check under the transparent approximation, but official distribution fitting and sensitivity to alternative feature definitions are required before using these features in a combined Psychobusiness model. No respondent-level records or scores are exported.
