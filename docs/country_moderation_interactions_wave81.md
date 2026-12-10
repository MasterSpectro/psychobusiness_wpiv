# Country moderation of cross-block associations — wave 81

**Workflow:** [GitHub Actions run 48583003623](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48583003623)  
**Artifact:** `psychobusiness-country-moderation-interactions`  
**Method:** weighted least-squares models with country fixed effects, within-country weighted midrank predictors, country-by-predictor interactions and HC3 robust Wald tests.

## Sample and scaling

The analysis uses 19,272 complete linked respondents across all 11 countries. Three ordinal predictors are transformed into within-country weighted midranks on [0,1]: generalized trust (`b4100`), agreement that income differences are too large (`b4150`) and the four-item objective knowledge correct count. This avoids assuming equal distances between response categories while allowing country-specific slope comparisons.

## Interaction tests

| Outcome | Base model R² | Country-interaction model R² | Incremental partial R² | HC3 joint Wald p-value |
|---|---:|---:|---:|---:|
| Price expected change (MAM) — trust + inequality slopes | 6.15% | 6.56% | 0.45% | 0.00047 |
| Price uncertainty (ERPS) — knowledge slope | 4.65% | 5.11% | 0.47% | 8.35 × 10⁻⁷ |
| Home-price uncertainty (ERPS) — knowledge slope | 3.90% | 4.22% | 0.33% | 0.00045 |
| Income uncertainty (ERPS) — knowledge slope | 4.13% | 4.49% | 0.38% | 1.40 × 10⁻⁵ |

The interaction terms are jointly detectable with HC3 covariance, but their incremental explanatory contribution is modest (0.33–0.47% partial R²). These p-values are not design-based CES survey inference and should be treated as exploratory.

## Country-specific slopes

Coefficients describe the outcome change from the bottom to the top of each country's weighted ordinal-rank distribution, conditional on the other Background predictors and country fixed effects.

- **Generalized trust → price expected change:** negative in all 11 countries; slope range −1.94 to −0.67 MAM percentage points.
- **Agreement that income differences are too large → price expected change:** positive in all 11 countries; slope range +0.95 to +5.11 MAM percentage points.
- **Objective financial knowledge → price uncertainty:** negative in all 11 countries; slope range −0.260 to −0.061 ERPS units.
- **Objective financial knowledge → home-price uncertainty:** negative in all 11 countries; slope range −0.221 to −0.055 ERPS units.
- **Objective financial knowledge → income uncertainty:** negative in all 11 countries; slope range −0.239 to −0.054 ERPS units.

The earlier unadjusted country rank correlations for knowledge and uncertainty had mixed signs in some countries. After conditioning on the other Background predictors and estimating within-country rank slopes, the association is negative in all 11 countries. This is a reminder that unadjusted correlations can be affected by confounding and country composition.

## Interpretation and limits

1. The signs of the main associations are consistent across countries after adjustment, while the magnitudes vary enough to produce statistically detectable interactions.
2. The country interactions add relatively little explanatory power. A pooled common-slope model remains a useful parsimonious baseline, but country moderation should be retained as a sensitivity and possibly as a hierarchical extension.
3. The financial-knowledge score remains a descriptive count with low internal consistency (KR-20=0.462); its slope is not evidence of a validated financial-literacy scale.
4. HC3 robust covariance does not account fully for the CES survey design, and the interaction p-values are not definitive inferential claims.
5. The results are conditional associations, not causal effects. MAM price expectations remain approximate and ERPS is an ordinal uncertainty feature.

## Decision

Retain country interactions as a required robustness layer for cross-block Psychobusiness models. The common directional patterns are encouraging, but country-specific magnitudes matter. Do not interpret the interactions as proof of 11 distinct national psychological types, and do not create a composite score or individual prediction product from this model.
