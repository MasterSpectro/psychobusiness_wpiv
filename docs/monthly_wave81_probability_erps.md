# Monthly CES wave 81 — robust probability block using MAM and ERPS

**Workflow:** [GitHub Actions run 48580390398](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48580390398)  
**Artifact:** `psychobusiness-monthly-wave81-probability-erps`  
**Method:** strict 10-bin validation, mass-at-midpoint (MAM) expected-change approximation, Expected Ranked Probability Score (ERPS) uncertainty, and weighted PCA.

## Eligibility

Wave 81 contains 20,035 records. A vector is retained if all ten entries are present, every probability is between 0 and 100, and the sum is 100.

| Family | Valid vectors | Two non-adjacent positive bins (retained for ERPS) |
|---|---:|---:|
| General prices (`c1152`) | 19,689 | 119 |
| Home prices (`c2151`) | 19,819 | 118 |
| Household income (`c3251`) | 19,842 | 172 |

The intersection valid for all three families is **19,632 respondents (97.99%)**, across all 11 countries. This ERPS-based analysis retains exactly-two-non-adjacent-bin histograms because ERPS is defined for sparse and multimodal probability vectors. That differs from the ECB's parametric distribution-fitting eligibility rule, which excludes those cases.

## Features

For each of the three ten-bin distributions, two features are constructed:

1. **MAM expected change:** the sum of bin probability shares multiplied by bin midpoints. Outer-bin midpoints use the fixed-width-four convention (±14). This is an approximation; it is not a fitted continuous-distribution mean.
2. **ERPS uncertainty:** the Expected Ranked Probability Score entropy, calculated as
   [
   ERPS(p)=sum_{k=1}^{9}P_k(1-P_k),
   ]
   where (P_k) is the cumulative probability through the (k)-th ascending bin. It is normalized by the ten-bin maximum ((K-1)/4=2.25). ERPS respects the ordering of outcome bins and requires no assumption about the distribution within a bin.

The ERPS measure follows Krüger and Pavlova (2023), [*Quantifying subjective uncertainty in survey expectations*](https://doi.org/10.1016/j.ijforecast.2023.06.001). Their paper explains that ERPS is well-defined for sparse and multimodal histograms and does not require a parametric distribution fit. The MAM mean remains an approximation, particularly for open-ended outer bins.

## Weighted PCA on six features

| Component | Eigenvalue | Explained variance | Cumulative |
|---|---:|---:|---:|
| PC1 | 2.8616 | 47.69% | 47.69% |
| PC2 | 1.2601 | 21.00% | 68.69% |
| PC3 | 0.9987 | 16.64% | 85.34% |
| PC4 | 0.6130 | 10.22% | 95.55% |
| PC5 | 0.1601 | 2.67% | 98.22% |

### Contribution pattern

- **PC1 — common subjective uncertainty:** the three ERPS features contribute 31.31% (home prices), 30.53% (prices) and 30.37% (income). MAM means contribute much less.
- **PC2 — price and home-price expected changes:** home-price MAM mean contributes 51.17%, price MAM mean 31.77%, income MAM mean 10.82%.
- **PC3 — expected income change:** income MAM mean contributes 82.18%, price MAM mean 16.13%.
- **PC4 — price versus home-price mean contrast:** price MAM mean contributes 46.60%, home-price MAM mean 45.90%.
- **PC5 — income and price uncertainty contrast:** income ERPS contributes 51.91%, price ERPS 47.85%.

This separates a common uncertainty dimension from expected-change features more cleanly than the earlier 12-feature pilot that combined SD, IQR and Shannon entropy. No psychological names are assigned.

## Robustness

- Weighted versus unweighted first-five cumulative variance: 98.22% versus 98.18%.
- Weighted/unweighted variable-contribution profile correlations: 0.9987–0.99998 across PCs 1–5.
- Country-stratified split halves (N=9,813 and 9,819) explain 98.16% and 98.28% cumulatively.
- Split-half contribution-profile correlations: 0.9974–0.99994 across the five PCs.

## Methodological boundaries

- ERPS is an ordinal uncertainty measure; it does not estimate an expected percentage change.
- MAM expected changes rely on bin midpoints and the assumed width of open-ended bins; they remain approximate.
- The ECB guide's official method instead fits isosceles triangular distributions for one/two adjacent bins and generalized beta distributions for three or more bins. Those fitted moments should be implemented as a separate replication before claiming equivalence with ECB implied expectations.
- This PCA is exploratory and does not validate a psychological scale, causal model or final index.

## Decision

**Retain the six-feature MAM–ERPS block as the preferred transparent probability-vector representation for further exploratory modelling.** It is more parsimonious than the earlier 12-feature midpoint/uniform block, preserves sparse and multimodal valid histograms through ERPS, and has excellent split-half stability. The MAM means must remain explicitly approximate pending an official generalized-beta/triangular replication.

No respondent-level features, coordinates or scores are exported.
