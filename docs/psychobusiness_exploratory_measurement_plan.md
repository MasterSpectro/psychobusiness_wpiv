# Psychobusiness — exploratory CES measurement plan

## Purpose

Use the CES instrument to discover empirically stable dimensions of household economic perceptions, expectations, financial attitudes and behaviours. The instrument's documented topics are a starting map of observable questions, not a pre-imposed psychological taxonomy. No latent construct is assumed to exist before the data support it.

## 1. Instrument domains available

The ECB's March 2026 aggregate-statistics guide describes four recurring domains: inflation; income and consumption; labour markets and economic growth; and housing and credit. The CES also contains one-time Background measures and quarterly labour-market/credit modules.

| Module | Observable question families | Intended analytical role |
|---|---|---|
| Background | Planning horizon; risk attitudes; trust; perceived inequality; financial knowledge; household and employment characteristics | Stable respondent-level attitudes, knowledge and controls |
| Monthly core | Price and inflation perceptions/expectations; 3-year inflation expectations; household income and spending; economic growth and unemployment expectations; housing prices; mortgage rates; liquidity and credit access; institutional trust | Repeated economic perceptions and expectations |
| Quarterly | Job search and employment prospects; probability of finding/losing a job; credit applications; late payments; stock-market expectations and uncertainty | Labour-market, credit and financial-vulnerability extensions |

These are questionnaire domains, not validated factors. The Background measures may be linked to Monthly/Quarterly observations only after the respondent-key checks and module-specific rules are applied.

## 2. Candidate measurement families

### A. Background attitudes and knowledge

- Planning horizon (`b4020`).
- Risk attitudes (`b4050`).
- Trust attitudes (`b4100`).
- Perceived inequality (`b4150`).
- Financial knowledge self-assessment and quiz items (`b5010`–`b5050`).
- Financial decisions (`b4010`).

The knowledge items must retain “Skipped,” “Don’t know,” and structural nonapplicability as separate states. Do not create a financial-literacy score until the exact questions, correct answers, routing and scoring rules are confirmed.

### B. Monthly economic expectations and perceptions

- Inflation: qualitative, open-ended and probabilistic measures, including 3-year and 5-year expectations.
- Housing: qualitative, open-ended and probabilistic home-price expectations.
- Household income: qualitative, open-ended and probabilistic expectations.
- Household spending: qualitative, open-ended and bracketed answers. In particular, the ECB combines `c6020` with `c6030`, and `c6120` with `c6130`; the open-ended fields must not be analysed alone.
- Economic outlook and unemployment: `c4010`, `c4020`, `c4030`, `c4031`.
- Housing finance: mortgage-rate expectations, credit access, liquidity and institutional trust; savings-account and mortgage-rate open-ended expectations (`c5014`, `c5114`) appear only in wave 81 of the current release.
- Employment and household controls: age, income quintile, employment status and other relevant characteristics.

### C. Quarterly behaviours and vulnerability

- Job-search status, job-search intensity, job offers and job satisfaction.
- Probabilities of finding a job, losing a job and looking for a job. These have different employment-status filters and must not be compared as if they shared a common respondent universe.
- Credit applications and application type.
- Late-payment experience and expectations.
- Stock-market expectation (`q5013`) and its conditional uncertainty item (`q5022`); the latter is currently blank in the released Quarterly file and is excluded pending reconciliation.

Multi-response grids must remain multiple-response/binary indicators; do not force them into a single ordinal scale.

## 3. Feature engineering rules

1. Preserve original variables and codes. Every derived feature must have a reproducible transformation record.
2. Use official response labels and filtering rules to distinguish substantive answers, explicit unknowns, refusals/skips, structural nonapplicability and conditional universes.
3. For probabilistic bins, apply the ECB eligibility rules: complete vector; component values in range; exact sum of 100; exclude two non-adjacent selected bins. Then estimate implied respondent-level distributions using the documented triangular/generalised-beta procedure. Keep old and new bin systems separate at wave 31.
4. For open-ended spending measures, follow the ECB's conditional combination of numeric and bracketed responses; inspect outliers and winsorisation sensitivity.
5. For qualitative items, preserve ordered categories and direction. Net balances may be produced for descriptive benchmarking but must not replace the original categories in exploratory measurement.
6. Use Monthly and Quarterly blended weights only for their documented module estimands. Background has no observed weight in the released CSV; when Background measures are joined to a Monthly/Quarterly panel, use the target module's weight only if the estimand and ECB rules justify it.

## 4. Multivariate strategy — staged, not pooled blindly

| Data type | Candidate method | Required checks |
|---|---|---|
| Nominal categorical | MCA | Sparse modalities, structural skips, country/wave coverage |
| Ordinal scales | Polychoric EFA / ordinal latent-variable models; MCA sensitivity | Category order, threshold stability, rare categories |
| Continuous/open-ended | PCA or EFA with suitable correlation matrix | Range, outliers, weighted winsorisation sensitivity, skew |
| Mixed numeric and categorical | FAMD or separate blocks followed by validated integration | Variable scaling, block dominance, missingness and comparability |
| Repeated respondent-wave features | Longitudinal/multilevel models after exploratory measurement | ID-wave uniqueness, country-wave balance, time invariance |

Do not run one PCA over all CES columns. Keep Background, Monthly and Quarterly blocks distinct at first. Combine blocks only after a justified respondent-level merge and measurement checks.

## 5. Validation and decision gates

- **Gate 1 — inventory:** all raw module columns matched to official variable labels; identify unmapped technical columns.
- **Gate 2 — quality:** missingness, special-response codes, category frequencies, probability-vector eligibility, outliers and country-wave coverage.
- **Gate 3 — comparability:** questionnaire versions, skip logic, country and wave measurement stability.
- **Gate 4 — discovery:** exploratory MCA/EFA/FAMD in separate measurement blocks; retain dimensions only when stable, interpretable and replicable.
- **Gate 5 — validation:** split-sample, bootstrap, wave holdout, country holdout and sensitivity to weights/missingness.
- **Gate 6 — construct proposal:** name dimensions only after the empirical structure is stable; distinguish observed indicators, latent dimensions and any later composite index.

## 6. Scientific boundary

The current evidence establishes that the CES offers a rich repeated measurement base and that respondent IDs support technically consistent module linkage. It does not yet validate a Psychobusiness factor structure, a score, a causal mechanism or a cross-country invariant construct. WPIV remains a separate workstream and is not modified by this exploratory plan.

## Official reference

European Central Bank (March 2026), *Consumer Expectations Survey: Guide to the computation of aggregate statistics*. The guide documents the CES modules, weights, question families, treatment of quantitative/bracketed responses and the method for probabilistic-bin distributions.


## 7. Initial empirical signal from the Background pilot

The first nominal MCA and item-level psychometric diagnostics have now been run. They suggest that:
- Objective financial-knowledge responses and their “Don’t know” modalities dominate the first two MCA axes.
- Trust, perceived inequality and planning horizon contribute more strongly to later axes.
- Excluding “Don’t know” responses preserves a similar five-axis cumulative inertia but changes the contribution pattern.
- Self-assessed financial knowledge is positively but modestly associated with the four objective items (Spearman rho 0.204); the four-item KR-20 is 0.462.

This is a useful early indication that subjective knowledge, demonstrated knowledge and broader attitudes should remain separate observed blocks until further validation. It is not evidence of a single validated financial-literacy scale or of final Psychobusiness dimensions.

Next gates are split-sample stability, country-specific stability, ordinal-method sensitivity, and then the repeated Monthly expectations block. Only after these checks should the empirical dimensions be named.
