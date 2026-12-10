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


## 8. Completed stability gate and Monthly wave-81 pilot

The Background MCA now passed a reproducible split-half test: the two country-stratified halves reproduce pooled variable-contribution profiles at correlations of 0.994–1.000 for the first five axes. Country-specific fits show more consistent profiles for the first three axes than for later axes. This supports retaining the pooled Background MCA as an exploratory map, not as a validated cross-country scale. Full results: [Background MCA report](background_mca_pilot.md), [stability workflow run 48574138020](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48574138020).

A separate nominal MCA was then run on the 13 qualitative Monthly items in wave 81, using the CES blended sampling weights in the primary fit:
- 20,035 observations, 11 countries, 100% complete on the selected variables.
- 60 observed categories; first five axes explain 30.77% of inertia.
- Weighted and unweighted contribution profiles are very similar (axis correlations 0.903–0.998).
- Country-stratified split halves reproduce pooled contribution profiles at 0.989–0.999.
- Country-specific profiles are broadly similar after matching axes for reordering, but this is not a formal measurement-invariance test.
- The selected wave has no explicit `-999` unknown responses, so the nominal no-DK sensitivity is identical to the baseline and provides no additional robustness evidence.

The selected Monthly block includes past and expected prices, home prices, household financial situation, income, economic outlook, spending, liquidity and credit access. It deliberately excludes probabilistic vectors, open-ended numeric answers, institutional trust ratings (0–10) and multiple-response grids; those require separate analytical methods. No factor names, index or respondent scores are proposed. Full report: [Monthly wave-81 MCA pilot](monthly_wave81_mca_pilot.md), [workflow run 48576202233](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48576202233).

### Updated next gates

1. **Temporal validation:** repeat the Monthly qualitative-block MCA on earlier compatible waves, audit category coding and questionnaire changes, then compare profiles across waves before any pooled longitudinal model.
2. **Separate measurement blocks:** analyse institutional trust ratings and probability-vector expectations with methods suited to their scales and distributions.
3. **Integration:** only after block-level stability, evaluate FAMD or a carefully specified latent-variable integration; do not merge all CES columns indiscriminately.
4. **Construct proposal:** name empirical dimensions only after temporal, country and method sensitivity checks. Keep observed measures, latent constructs and any later index conceptually distinct.


The Monthly temporal validation has also completed on waves 73, 76, 79, 80 and 81 using the same 13 qualitative variables and blended weights. Each wave has 19,268–20,111 complete observations, all 11 countries and the same 60 observed categories. The first-five cumulative inertia ranges narrowly from 30.37% to 31.23%. Compared with wave 81, same-numbered axis contribution-profile correlations are 0.914–0.998 for wave 73, 0.973–0.986 for wave 76, 0.970–0.997 for wave 79 and 0.926–0.998 for wave 80. The one-to-one axis matching preserves the same order in all comparisons. This passes a **descriptive temporal reproducibility gate** for this particular qualitative block, not a formal longitudinal invariance test. The panel may include repeated respondents. One rare modality, `c1010=4`, occurs below 1% in waves 76 and 81 and will be monitored. Full report: [Monthly temporal stability](monthly_mca_temporal_stability.md), [workflow run 48576751756](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48576751756).

The next methodological priority is ordinal sensitivity for the qualitative block, followed by separate analyses of the 0–10 trust items and the probability-vector expectation families. Only after those separate blocks are understood should they be integrated.


An ordinal sensitivity was run on the same wave-81 Monthly block using weighted midrank Spearman-style PCA. The official category labels were used to order increase/decrease responses from decrease-a-lot through no-change to increase-a-lot, while financial-situation and credit-access categories retained their stated order. The weighted PCA's first five components explain 67.99% of rank-score variance; the weighted/unweighted contribution profiles correlate 0.984–0.999. Stratified split-half profile correlations range from 0.898 to 0.996, with PC2–PC3 less stable than the other components. This is a complementary ordinal sensitivity, not a polychoric model, and its explained-variance percentages must not be compared directly with MCA inertia. It confirms that the structure depends partly on the treatment of response scales; no scale or construct is validated. Full report: [ordinal rank-PCA sensitivity](monthly_wave81_ordinal_sensitivity.md), [workflow run 48577186846](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48577186846).

The next steps are a formal ordinal latent-variable sensitivity where justified, separate trust-scale and probabilistic-vector analyses, and then an explicit mixed-block integration design. The current evidence supports multidimensional exploratory structure, not a final Psychobusiness index.


## 9. Separate institutional-trust block — wave 80

A wave-availability audit established that the five institutional-trust ratings (`c8011_1`–`c8011_5`) are populated in waves 74, 77 and 80 of the 2026 Monthly release, but not in wave 81. Wave 80 is therefore the latest available wave for this block; wave-81 blanks are structural fielding absence, not respondent-level nonresponse.

The weighted ordinal analysis of wave 80 uses 18,679 complete cases from 19,268 records (96.94%), excluding 589 respondents with at least one explicit `-999` “Do not know” response. The weighted midrank Spearman matrix yields a standardized alpha of 0.9406 and a dominant first component explaining 80.91% of variance. Country-specific alpha ranges 0.9313–0.9491; the stratified split-half contribution profiles correlate 0.995–1.000. Weighted and unweighted results are nearly identical.

This is strong evidence for an internally coherent observed institutional-trust block in wave 80. It is not formal measurement invariance or construct validation; the high alpha may also reflect item redundancy. The next trust-specific gate is temporal replication on waves 74 and 77 and a formal ordinal latent-variable sensitivity. Full report: [Monthly wave-80 trust block](monthly_wave80_trust_block.md), [workflow run 48578467383](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48578467383). The initial wave-81 run was correctly rejected as unavailable and is not used as evidence.


The trust block also passed a descriptive temporal replication check across the three waves where it is fielded (74, 77 and 80). Standardized alpha is 0.9392–0.9406, PC1 explains 80.56%–80.91% of rank-score variance, and the off-diagonal weighted Spearman correlation-matrix profiles correlate 0.9923 (wave 74 vs 80) and 0.9970 (wave 77 vs 80). The five item contributions to PC1 are nearly unchanged. This is unusually strong descriptive replication, but not formal longitudinal measurement invariance or proof that the items are nonredundant. Full report: [trust temporal replication](monthly_trust_temporal_replication.md), [workflow run 48579097119](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48579097119).

The empirical measurement map now has three distinct, reproducible pieces: (i) Background exploratory MCA with strong split-half but mixed later-axis country stability; (ii) Monthly qualitative expectations with strong temporal stability across five waves and good ordinal-rank sensitivity; and (iii) a highly coherent institutional-trust block fielded intermittently in waves 74, 77 and 80. They must remain separate until formal ordinal measurement models and a justified mixed-block integration are tested.


## 10. Probabilistic expectations — wave 81

A strict audit of the three 10-bin probability vectors in wave 81 found 19,570 eligible price vectors, 19,701 eligible home-price vectors and 19,670 eligible income vectors after enforcing the 0–100 component range, exact 100-point total and exclusion of exactly two non-adjacent selected bins. The all-three-family intersection contains 19,327 respondents (96.47%) across all 11 countries; no zero vectors occur in this wave.

A first multivariate pilot transformed each eligible vector into four transparent summaries (bin-midpoint expected change, midpoint/uniform SD, piecewise-uniform IQR and normalized entropy), then performed weighted PCA on the resulting 12 features. PC1 explains 61.50% and is broadly driven by dispersion/uncertainty summaries across all three topics. PCs 2–4 are mainly contrasts in price/home-price expected changes and expected income change. The five components explain 91.00%; weighted and unweighted contribution profiles are nearly identical, and split-half profile correlations range from 0.945 to 1.000.

**Important boundary:** this is a bin-midpoint/uniform approximation, not the ECB's official fitted triangular/generalized-beta moments. The ECB guide specifies triangular fits for one or two adjacent bins, generalized-beta fits for three or more bins, and the strict vector eligibility conditions. The approximate features are exploratory only. The next gate is to implement the official distribution-fitting algorithm and compare its respondent-level mean/IQR features with this approximation. Full report: [Monthly wave-81 probability block](monthly_wave81_probability_block.md), [workflow run 48579908058](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48579908058).


A more parsimonious probability-vector representation was then tested using mass-at-midpoint (MAM) expected-change approximations and the Expected Ranked Probability Score (ERPS) as an ordinal uncertainty measure. ERPS retains sparse and multimodal valid histograms, including exactly-two-non-adjacent-bin cases, without imposing a parametric distribution fit. The all-three-family valid intersection rises to 19,632 (97.99%) across all 11 countries. A six-feature weighted PCA (three MAM means and three ERPS uncertainty measures) yields a common uncertainty component (PC1 47.69%) and separate expected-change components for prices/home prices and income. Weighted/unweighted profile correlations are 0.9987–1.000; split-half profile correlations are 0.9974–0.9999. This is currently the preferred transparent exploratory representation, but MAM means remain approximations for open-ended bins. ERPS follows Krüger and Pavlova (2023); it is not a mean forecast. The ECB's triangular/generalized-beta fitted moments remain a separate replication gate. Full report: [MAM–ERPS probability block](monthly_wave81_probability_erps.md), [workflow run 48580390398](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48580390398).


## 11. First empirical cross-block Psychobusiness test

Background respondents were linked to their wave-81 Monthly records using the verified respondent identifier. All 20,035 wave-81 respondents linked to Background; 19,272 (96.19%) had complete data for the six expectation outcomes and all specified Background predictors. Weighted least-squares models include country fixed effects and HC3 heteroskedasticity-robust standard errors.

The overall weighted R² ranges from 3.41% to 6.95%. The pattern is differentiated: the trust/inequality block has the largest conditional contribution to expected price changes (partial R² 2.70%), while the financial-knowledge block contributes most to uncertainty in prices, home prices and income (partial R² 2.99%, 2.57% and 2.69%). Planning horizon, risk attitudes and decision control add less conditional explanatory information in this specification.

A country-stratified 70/30 holdout (N=13,491 train; 5,781 test) retains positive weighted R² for all six outcomes, ranging from 2.15% to 6.22%. This is an encouraging internal replication of the associations, but the explanatory and predictive power remains modest. It is not external or temporal validation, and no causal claim is warranted.

This is the first direct empirical bridge from Background behavioural/attitudinal information to contemporaneous subjective economic expectations. It supports investigating Psychobusiness as a multivariate empirical framework, while ruling out premature claims of a validated index or high-accuracy individual prediction. Full report: [Background × Monthly wave-81 associations](background_monthly_wave81_associations.md), [workflow run 48581165966](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48581165966).

### Next validation gates

1. Test country heterogeneity in the trust/inequality and financial-knowledge associations.
2. Replicate the cross-block models on a later monthly wave with comparable probability-vector and Background fields.
3. Compare a parsimonious predictor specification with the full categorical model in a second holdout or later wave.
4. Only after those tests, consider a formal multiblock latent-variable model. Keep the observed measures, exploratory dimensions and any eventual index separate.


The country-heterogeneity audit then examined weighted within-country rank correlations for objective knowledge, generalized trust and the perceived-inequality response. The generalized-trust item (`b4100`) is negatively correlated with the MAM price-expectation approximation in all 11 countries (range -0.163 to -0.060). The `b4150` response category is positively correlated with that outcome in all 11 countries (0.048 to 0.276), but its substantive direction must not be interpreted until the exact statement wording is verified. Knowledge-count associations with ERPS uncertainty are mixed across countries: negative in 8/11 for price uncertainty and 7/11 for income uncertainty. This argues against imposing one universal knowledge–uncertainty slope. Full report: [cross-block country heterogeneity](cross_block_country_heterogeneity_wave81.md), [workflow run 48581615318](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48581615318).

The next gate is to verify the exact wording of `b4150`, estimate country interactions in a weighted multilevel/interaction model, and replicate the cross-block associations in a later wave. The trust × price relationship is the strongest common candidate; knowledge × uncertainty should be modelled as potentially country-dependent.


The exact wording of `b4150` has now been verified in the ECB Microdata Guide: “Differences in income in the country you currently live in are too large.” Thus the consistently positive within-country correlation (0.048–0.276) with the MAM price-expectation approximation means that stronger agreement with this normative inequality statement is associated with higher expected price changes. This remains non-causal and should be tested in an adjusted interaction model. The prior wording ambiguity is resolved.


## 12. Temporal replication of cross-block associations

The Background × Monthly models were repeated on waves 73, 76 and 81, each linked to the same Background respondent file and using the same three 10-bin probability families. Complete model Ns are 19,364, 19,422 and 19,272 respectively.

The trust/inequality block's partial R² for expected price change is 2.24%, 2.43% and 2.70% across waves 73, 76 and 81. Generalized trust's category-10 coefficient versus category 0 is negative in every wave; the b4150 strongest-agreement coefficient versus strongest-disagreement is positive in every wave. The financial-knowledge block is the largest conditional predictor block for price, home-price and income ERPS uncertainty in all three waves, with partial R² from 2.01% to 3.03%. The correct-count categories 3 and 4 have negative coefficients for the uncertainty outcomes across all three waves.

This passes a **descriptive temporal replication gate** for the main cross-block associations. It does not constitute independent external validation because the CES panel may contain recurring respondents, and it does not justify causal or high-accuracy prediction claims. Overall weighted R² remains modest (approximately 3.4%–8.8%). Full report: [Background × Monthly temporal replication](background_monthly_temporal_associations.md), [workflow run 48582033857](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48582033857).

The research now has an empirical bridge between Background behavioural/attitudinal information and economic expectation distributions, replicated across three waves. The next validation is a formal country-moderation test with survey-design-aware inference, followed by prospective replication when new CES waves become available.


## 13. Country moderation — adjusted cross-block models

A weighted interaction analysis was run on the 19,272 complete wave-81 linked cases. Generalized trust, agreement that income differences are too large, and objective knowledge count were transformed to within-country weighted midranks. Country-specific slopes were then estimated with country fixed effects and HC3 robust covariance.

After adjustment, all 11 country-specific slopes have the same direction:
- generalized trust is negatively associated with MAM expected price changes (slope range −1.94 to −0.67);
- stronger agreement that income differences are too large is positively associated with MAM expected price changes (+0.95 to +5.11);
- objective knowledge count is negatively associated with ERPS uncertainty in prices (−0.260 to −0.061), home prices (−0.221 to −0.055) and income (−0.239 to −0.054).

Country interaction terms are jointly detectable under HC3 covariance (p-values 0.00047 or smaller), but incremental partial R² is modest (0.33%–0.47%). Thus direction is broadly common while magnitude varies by country. The earlier unadjusted mixed knowledge–uncertainty correlations were affected by covariate and country composition; adjusted within-country rank slopes are negative in every country.

These p-values are exploratory and not design-based CES survey inference. The results do not establish causal effects or national psychological types. Full report: [country moderation interactions](country_moderation_interactions_wave81.md), [workflow run 48583003623](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48583003623).

The evidence now supports a preliminary Psychobusiness empirical architecture with separate blocks and cross-block associations, but not a composite score. Next gates are prospective wave replication, survey-design-aware uncertainty estimates, and a formal multiblock measurement model with country moderation.
