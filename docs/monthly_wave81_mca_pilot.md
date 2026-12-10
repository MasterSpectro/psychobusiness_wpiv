# Monthly CES wave 81 — weighted MCA pilot

**Workflow:** [GitHub Actions run 48576202233](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48576202233)  
**Artifact:** `psychobusiness-monthly-wave81-mca-pilot`  
**Wave:** 81  
**Method:** nominal MCA on 13 qualitative variables; blended CES weights in the primary fit, unweighted comparison and country/split-half diagnostics. No respondent coordinates are exported.

## Sample and variable block

- Raw wave-81 records: 20,035.
- Complete cases on the 13 active variables: 20,035 (100%).
- Countries: AT, BE, DE, EL, ES, FI, FR, IE, IT, NL and PT.
- Active variables:
  - Prices: `c1010` (past), `c1110` (next 12 months), `c1210` (3 years), `c2110` (home prices).
  - Household financial situation: `c3010` (past), `c3110` (future).
  - Income: `c3210` (future qualitative).
  - Economy: `c4010` (next 12 months).
  - Spending: `c6010` (past), `c6110` (future).
  - Liquidity and credit access: `c7010`, `c7111`, `c7121`.
- Observed categories: 60 across 13 active variables.
- No explicit `-999` unknown values or other excluded negative sentinel values occurred in these 13 items in wave 81. Therefore the no-DK sensitivity is numerically identical to the baseline; it is not an independent robustness result.

The probabilistic vectors, open-ended numeric responses, 0–10 institutional trust scales, and multiple-response grids were deliberately excluded. They require separate distributions, numeric or multiple-response methods and should not be mixed into this MCA without a justified mixed-data design.

## Inertia spectrum

| Dimension | Eigenvalue | Weighted explained inertia | Cumulative |
|---|---:|---:|---:|
| 1 | 0.36625 | 10.13% | 10.13% |
| 2 | 0.23128 | 6.40% | 16.53% |
| 3 | 0.19673 | 5.44% | 21.97% |
| 4 | 0.17408 | 4.82% | 26.78% |
| 5 | 0.14396 | 3.98% | 30.77% |

Total inertia is 3.61538462, exactly matching ((K-J)/J) for 60 categories and 13 active variables.

## Variable contributions

| Variable | Dim 1 | Dim 2 | Dim 3 | Dim 4 | Dim 5 |
|---|---:|---:|---:|---:|---:|
| `c1010` past prices | 8.00% | 12.43% | 5.08% | 11.35% | 3.31% |
| `c1110` 12-month price expectations | 9.78% | 14.08% | 6.57% | 12.94% | 3.38% |
| `c1210` 3-year price expectations | 8.66% | 12.34% | 5.57% | 10.80% | 2.72% |
| `c2110` home-price expectations | 5.05% | 7.35% | 2.80% | 7.06% | 1.75% |
| `c3010` past financial situation | 10.81% | 4.94% | 14.15% | 6.74% | 19.58% |
| `c3110` future financial situation | 11.06% | 5.18% | 16.49% | 6.34% | 21.67% |
| `c3210` future household income | 5.34% | 7.51% | 8.31% | 5.82% | 9.04% |
| `c4010` economic outlook | 2.62% | 3.62% | 1.89% | 1.27% | 0.96% |
| `c6010` past spending | 9.54% | 11.03% | 4.57% | 10.66% | 1.92% |
| `c6110` future spending | 10.03% | 12.01% | 5.04% | 10.97% | 2.02% |
| `c7010` sufficient liquidity | 2.11% | 2.28% | 0.36% | 0.12% | 0.33% |
| `c7111` past credit access | 8.41% | 3.47% | 14.24% | 8.52% | 16.71% |
| `c7121` expected credit access | 8.59% | 3.75% | 14.93% | 7.42% | 16.61% |

## Robustness diagnostics

### Weight sensitivity

The weighted and unweighted fits have nearly identical first-five cumulative inertia (30.77% vs 31.10%). The correlation between weighted and unweighted variable-contribution profiles is 0.998 for Dimension 1, 0.998 for Dimension 2, 0.962 for Dimension 3, 0.903 for Dimension 4 and 0.996 for Dimension 5. The primary report retains the CES blended weights.

### Split-half stability

Two country-stratified halves (N=10,014 and N=10,021) reproduce the five pooled variable-contribution profiles with correlations from 0.989 to 0.999. This is strong split-half stability for the selected wave-81 block.

### Country-specific fits

All 11 country-specific weighted fits completed (N ranges from 959 to 3,347). Their first-five cumulative inertia ranges from 30.62% to 33.76%. After matching axes by contribution-profile correlation to account for axis reordering, country-to-pooled correlations are:
- Dimension 1: 0.912–0.987.
- Dimension 2: 0.805–0.992.
- Dimension 3: 0.888–0.979.
- Dimension 4: 0.803–0.939.
- Dimension 5: 0.882–0.987.

These correlations describe similarities in the 13-variable contribution profiles; they do not establish formal cross-country measurement invariance. The smaller country samples and nominal treatment of naturally ordered response categories also matter.

## Preliminary interpretation — no factor names assigned

- The first two axes receive broad contributions from past and expected price perceptions, household spending and household financial situation.
- Later axes receive relatively larger contributions from past/future household financial situation and credit access.
- The general economic outlook item `c4010` and sufficient liquidity `c7010` contribute little to these five axes. This may reflect low discriminatory power in this specific wave/block, but requires category-frequency and alternative-method checks before any substantive conclusion.
- The first five axes explain 30.77% of inertia. This is a multidimensional structure, not a single dominant dimension.

## Decisions and next validation gates

1. Retain this as a reproducible weighted exploratory map for wave 81 only.
2. Do not compare its axes directly with the Background MCA: the variables, sample, category structure and weights differ.
3. Do not interpret the no-DK fit as evidence of robustness because there were no explicit unknowns in the selected sample.
4. Next, test temporal reproducibility on earlier compatible waves and check category frequencies/questionnaire versions before pooling waves.
5. Analyse the 0–10 institutional trust items and probabilistic expectation vectors in separate blocks; only then consider a justified mixed-data integration.
6. Do not create a score, clusters or named latent constructs at this stage.

This report contains aggregate diagnostics only. No individual respondent coordinates, scores or records are exported.
