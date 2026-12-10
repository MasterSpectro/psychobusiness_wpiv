# Monthly CES wave 81 — ordinal rank-PCA sensitivity

**Workflow:** [GitHub Actions run 48577186846](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48577186846)  
**Artifact:** `psychobusiness-monthly-wave81-ordinal-sensitivity`  
**Method:** weighted midrank Spearman-style correlation matrix followed by PCA; unweighted comparison, country-specific fits and stratified split-half diagnostics.

## Why this sensitivity was run

The primary Monthly MCA treats response categories as nominal. Several selected responses nevertheless have a defensible substantive order. This sensitivity maps them using official labels, then applies weighted midranks and weighted PCA. It is not a polychoric factor model and must not be read as one.

Ordinal coding:
- Five-category increase/decrease items (`c1010`, `c1110`, `c1210`, `c2110`, `c3210`, `c6010`, `c6110`): decrease a lot < decrease a little < no change < increase a little < increase a lot.
- Financial situation (`c3010`, `c3110`) and credit access (`c7111`, `c7121`): preserve the official order from much worse/much harder to much better/much easier.
- Economic outlook (`c4010`): shrink < neither grow nor shrink < grow.
- Liquidity (`c7010`): no < yes.

## Weighted PCA results

| Component | Eigenvalue | Explained variance | Cumulative |
|---|---:|---:|---:|
| PC1 | 3.85695 | 29.67% | 29.67% |
| PC2 | 1.88433 | 14.49% | 44.16% |
| PC3 | 1.19798 | 9.22% | 53.38% |
| PC4 | 1.01742 | 7.83% | 61.21% |
| PC5 | 0.88170 | 6.78% | 67.99% |

Largest variable contributions:
- **PC1:** future financial situation `c3110` (12.99%), past financial situation `c3010` (12.62%), 12-month price expectations `c1110` (12.10%), past prices `c1010` (10.01%), expected credit access `c7121` (9.91%).
- **PC2:** expected household income `c3210` (14.68%), future spending `c6110` (10.50%), home-price expectations `c2110` (9.34%), past credit access `c7111` (9.33%).
- **PC3:** economic outlook `c4010` (20.21%), expected income `c3210` (18.89%), past credit access `c7111` (18.00%), liquidity `c7010` (13.09%), expected credit access `c7121` (12.21%).
- **PC4:** past spending `c6010` (30.55%) and future spending `c6110` (25.95%).
- **PC5:** sufficient liquidity `c7010` (65.25%), with smaller contributions from home prices and expected credit access.

These are contribution descriptions only; no psychological labels are assigned.

## Robustness

- Weighted versus unweighted contribution-profile correlations are 0.984–0.999 across the first five components.
- The two country-stratified split halves (N=10,014 and 10,021) reproduce contribution profiles at correlations 0.898–0.996. PC2 and PC3 are less stable than PC1, PC4 and PC5.
- The first-five cumulative explained variance across country-specific fits ranges from 66.42% to 71.35% (country Ns 959–3,347).

## Interpretation and limits

1. The ordinal treatment produces a coherent alternative view: the first component is shared across household financial situation, price expectations and credit access; other components isolate income/economic outlook, spending and liquidity patterns.
2. The PCA and nominal MCA percentages are not directly comparable because they use different geometries and correlation structures. The ordinal sensitivity is a complementary diagnostic, not a replacement for MCA.
3. Weighted midranks approximate a rank-based ordinal association structure. They do not estimate polychoric correlations or a threshold latent-variable model.
4. The split-half stability is good overall but weaker for PC2–PC3; these components should not yet be treated as stable scales.
5. No score, cluster or named latent construct is validated by this analysis.

## Decision

Retain both nominal MCA and ordinal rank-PCA as complementary exploratory views. The overlap in the prominent household-financial and price-expectation variables supports further investigation, while the component-specific differences reinforce the need to preserve method sensitivity. A formal ordinal latent-variable model and validation on further waves remain future gates.

Only aggregate diagnostics are exported; no respondent-level coordinates or scores are released.
