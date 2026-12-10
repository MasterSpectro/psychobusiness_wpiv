# Background × Monthly — temporal replication across waves 73, 76 and 81

**Workflow:** [GitHub Actions run 48582033857](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48582033857)  
**Artifact:** `psychobusiness-background-monthly-temporal-associations`  
**Method:** weighted least-squares cross-block models with country fixed effects and HC3 robust standard errors, repeated separately on three waves with the same 10-bin probability families.

## Samples

| Wave | Monthly records | Linked to Background | Complete model cases |
|---|---:|---:|---:|
| 73 | 20,068 | 20,068 | 19,364 |
| 76 | 20,111 | 20,111 | 19,422 |
| 81 | 20,035 | 20,035 | 19,272 |

All three waves cover the same 11 countries. The same Background predictor definitions and six probability-derived outcomes are used in each wave.

## Replication of key predictor-block effects

Partial R² is the conditional contribution of the predictor block after accounting for the other Background blocks and country fixed effects.

### Trust and perceived inequality → expected price change

| Wave | Partial R² | Trust category 10 vs 0 coefficient | Inequality agreement category 7 vs 1 coefficient |
|---|---:|---:|---:|
| 73 | 2.24% | -1.41 | +0.66 |
| 76 | 2.43% | -2.26 | +0.57 |
| 81 | 2.70% | -2.59 | +0.75 |

The generalized-trust coefficient is negative in all three waves. The coefficient for strong agreement that income differences are too large is positive in all three waves. The latter is not statistically distinguishable from zero at conventional levels in waves 73 and 76 in this specification, but is positive in wave 81. Coefficients are category contrasts against the lowest response category, not linear marginal effects.

### Financial knowledge → subjective uncertainty (ERPS)

| Outcome | Wave 73 partial R² | Wave 76 partial R² | Wave 81 partial R² |
|---|---:|---:|---:|
| Price uncertainty | 2.89% | 2.29% | 2.99% |
| Home-price uncertainty | 2.44% | 2.01% | 2.57% |
| Income uncertainty | 3.03% | 2.24% | 2.69% |

The financial-knowledge block is the largest conditional predictor block for all three ERPS uncertainty outcomes in every tested wave. The coefficients for knowledge correct-count categories 3 and 4, relative to 0 correct answers, are negative for price and income uncertainty in all three waves, and negative for home-price uncertainty in the three waves as well. This is consistent with lower reported distributional uncertainty among respondents with more correct answers, conditional on the included variables. The four-item knowledge count remains a descriptive predictor, not a validated scale (KR-20=0.462).

## Overall model fit

Weighted in-sample R² ranges:
- Wave 73: 4.08%–8.84%.
- Wave 76: 3.61%–7.97%.
- Wave 81: 3.41%–6.95%.

The explanatory power is modest but the main block-level patterns replicate over the three observed waves.

## Interpretation and limitations

1. The association between generalized trust and expected price changes is directionally stable across waves; agreement that income differences are too large also has a consistently positive price-expectation coefficient.
2. The financial-knowledge block repeatedly contributes most to the three subjective-uncertainty models. This is the clearest replicated link between Background information and Monthly expectations.
3. The CES panel may contain the same respondents in multiple waves. This is temporal replication of model patterns, not independent external validation.
4. The MAM expectation means are approximate; ERPS uncertainty is ordinal and nonparametric.
5. HC3 robust standard errors are not a full design-based survey variance estimator. No causal interpretation is warranted.
6. The model's modest R² rules out claims of strong individual prediction or a validated Psychobusiness index at this stage.

## Decision

**Pass a descriptive temporal replication gate for the principal cross-block associations.** The empirical Psychobusiness hypothesis is supported in a limited but meaningful sense: Background financial knowledge, generalized trust and normative inequality attitudes carry repeatable information about contemporaneous subjective economic expectations. The signal is outcome-specific, modest in size and not uniformly identical across countries.

The next step is to test country moderation formally and replicate on future waves. Preserve the separation between observed predictors, empirical dimensions and any future composite index.
