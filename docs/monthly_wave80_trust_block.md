# CES Monthly institutional trust — wave 80 ordinal block

**Workflow:** [GitHub Actions run 48578467383](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48578467383)  
**Artifact:** `psychobusiness-monthly-wave80-trust-block`  
**Method:** weighted midrank Spearman correlation matrix, PCA and standardized reliability diagnostics; unweighted comparison, country fits and stratified split-half replication.

## Availability audit

The five trust items are not fielded in every wave. In the 2026 Monthly release, the complete five-item block is populated in waves 74, 77 and 80; it is blank in waves 73, 75, 76, 78, 79 and 81. Wave 80 is therefore the latest available wave in this release. Do not infer missing responses in wave 81; the block was not present there.

The five items are:
- `c8011_1`: trust in the European Central Bank.
- `c8011_2`: trust in the European Commission.
- `c8011_3`: trust in the European Parliament.
- `c8011_4`: trust in the United Nations.
- `c8011_5`: trust in the National Central Bank.

Each uses the 0–10 scale from “No trust at all” to “Complete trust”, with `-999` as “Do not know”.

## Sample and explicit unknowns

- Raw wave-80 observations: 19,268 across all 11 countries.
- Complete cases after excluding explicit `-999` answers: 18,679 (96.94%).
- Respondents with at least one “Do not know”: 589.
- Item-level `-999` counts: ECB 380; European Commission 381; European Parliament 316; United Nations 360; National Central Bank 328.
- No other negative special codes were observed for these five items.

The five item-level DK counts overlap; they must not be summed to obtain the number of unique respondents excluded.

## Weighted ordinal PCA and reliability

| Diagnostic | Result |
|---|---:|
| Mean inter-item weighted Spearman correlation | 0.7601 |
| Standardized alpha from weighted Spearman matrix | 0.9406 |
| First component eigenvalue | 4.0457 |
| First component explained variance | 80.91% |
| First five components cumulative variance | 100% |

All five item contributions to PC1 are substantial and relatively balanced: ECB 20.72%, European Commission 21.50%, European Parliament 21.30%, United Nations 17.70%, National Central Bank 18.78%. The remaining components are much smaller.

The unweighted comparison is very similar: standardized alpha 0.9413 and PC1 explains 81.08%. The result is therefore not materially driven by the blended sampling weights in this descriptive analysis.

## Country and split-half diagnostics

All 11 country-specific fits completed:
- Standardized alpha ranges from 0.9313 to 0.9491.
- PC1 explains between 78.70% and 83.20% of rank-score variance.
- Country sample sizes range from 915 to 3,052 complete respondents.

Two country-stratified split halves (N=9,337 and 9,342) produce standardized alpha values of 0.9426 and 0.9386. The variable-contribution profiles correlate from 0.9947 to 0.9999 across the five components.

## Interpretation and limits

1. The five trust ratings show a strong common ordinal association pattern in wave 80. A single dominant component accounts for approximately 81% of rank-score variance.
2. The high standardized alpha is consistent with a coherent institutional-trust response block, but it may also indicate substantial item redundancy. It does not alone establish construct validity.
3. Country-specific descriptive consistency is encouraging, but formal configural, metric or scalar measurement invariance has not been tested.
4. This is weighted midrank Spearman PCA, not a polychoric CFA/IRT model. A formal ordinal latent-variable model remains a separate validation step.
5. The result applies to the wave-80 respondent universe and the five specified institutions. It should not be assumed to describe wave 81 or all CES waves because the item block is not fielded every month.
6. No Psychobusiness composite index or causal interpretation is proposed.

## Decision

Retain the five items as a promising, internally coherent institutional-trust block for wave 80. Before integrating it with the broader Psychobusiness measurement map, test temporal replication across waves 74 and 77, inspect country-specific item thresholds, and run a formal ordinal latent-variable sensitivity. Keep the trust block separate from economic expectations until that work is complete.

Only aggregate diagnostics are exported; no respondent-level scores or coordinates are released.
