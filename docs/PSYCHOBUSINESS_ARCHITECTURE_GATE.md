# Psychobusiness — architecture gate for cross-block dimensions

**Date:** 10 December 2026  
**Status:** pre-specified analysis gate; no global latent dimension or index is validated.

## 1. Purpose

This document specifies how independently analysed CES blocks may be connected without confusing a reproducible statistical axis, a reflective psychological construct, a predictive feature and a composite index.

The governing sequence is:
1. validate each measurement block using methods appropriate to its response scale and survey design;
2. define a common respondent-wave sample and document selection/missingness;
3. estimate cross-block shared structure with equalized block influence;
4. test stability and transportability out of sample;
5. name a common dimension only if its measurement and substantive interpretation survive the gates below.

WPIV remains a separate confirmatory programme. No multivariate result may be used to alter the frozen WPIV specification.

## 2. Block inventory and current evidential status

| Block | Observed content | Current evidence | Current decision |
|---|---|---|---|
| Background attitudes and decisions | financial decisions, planning horizon, risk attitude, generalized trust, perceived inequality | nominal MCA on 165,882 complete cases; first five axes explain 18.44% of inertia; split-half contribution profiles highly reproducible | retain as a multidimensional descriptive block; do not label axes as validated factors |
| Objective and subjective financial knowledge | self-assessment plus four objective CES questions and Don't-know responses | KR-20 = 0.462; objective and self-assessed knowledge are only modestly associated | do not treat as a unidimensional validated scale; retain separate indicators/counts |
| Monthly qualitative expectations and economic perceptions | prices, household financial situation, income, spending, credit access, outlook and liquidity | weighted MCA reproduced across waves 73, 76, 79, 80 and 81; ordinal rank-PCA is a complementary sensitivity | retain the block's descriptive structure; formal invariance remains required before comparing latent scores |
| Probabilistic expectations | price, home-price and income probability vectors; MAM expected-change approximations and ERPS ordinal uncertainty | high vector eligibility; weighted PCA shows a common ERPS-dominated axis across the three expectation domains; strong split-half and weighted/unweighted stability | retain expected-change and uncertainty as separate features; ERPS is a distributional uncertainty statistic, not automatically a psychological trait |
| Institutional trust | five 0–10 ratings: ECB, European Commission, European Parliament, UN and national central bank | high alpha and first-component dominance; ordinal CFA/invariance workflow has been launched | no factor acceptance until absolute fit, parameters, category support, invariance and temporal sensitivity are inspected |
| Socio-economic context | country, income quintile, employment, age and other respondent characteristics | available as stratifiers, controls or moderators | do not enter these variables as psychological indicators by default |

Generalized interpersonal trust in Background (b4100) and institutional trust in Monthly (c8011_1–c8011_5) are different constructs and must not be merged by name alone.

## 3. Candidate bridges — hypotheses, not findings

The following are hypotheses to test on linked respondent-wave records. They are not approved factor names.

### B1. Subjective economic uncertainty

- Within-block evidence: ERPS for price, home-price and income distributions contributes strongly to a common probabilistic-block axis.
- Cross-block question: do Background risk attitudes, financial knowledge, generalized trust or perceived financial vulnerability explain stable individual differences in ERPS after country and relevant context are controlled?
- Guardrail: an association with ERPS does not make knowledge, risk or trust indicators reflective items of one uncertainty scale.

### B2. Perceived economic vulnerability and adjustment

- Candidate indicators: past/current financial situation, liquidity, spending decisions/intentions, income expectations and related qualitative responses.
- Cross-block question: do these indicators share a stable axis across Background and Monthly data, beyond country composition?
- Guardrail: observed hardship, expected income change and a spending decision are not interchangeable manifestations of one psychological trait.

### B3. Trust, social attitudes and economic expectations

- Candidate indicators: generalized trust, institutional trust, perceived inequality and expectation outcomes.
- Cross-block question: does the institutional-trust block show convergent but discriminable associations with generalized trust and perceived inequality?
- Guardrail: test discriminant validity first; do not presume that generalized and institutional trust are one factor.

### B4. Financial knowledge and decision capability

- Candidate indicators: objective item responses, Don't-know behaviour, self-assessed knowledge, planning horizon and financial decisions.
- Cross-block question: do these variables provide distinct and stable predictive information?
- Guardrail: KR-20 = 0.462 precludes presenting the four objective items as a validated reflective scale. Keep objective correctness, Don't-know response and self-assessment distinguishable.

## 4. Cross-block estimation protocol

### 4.1 Sample construction

- Use exact respondent ID, country and wave keys; validate one-to-one or explicitly many-to-one joins before estimation.
- Report raw counts, eligible vectors, linked counts, complete-case counts and missingness by block, country and wave.
- Keep the individual-wave as the observational unit. Repeated respondents must not be treated as independent across waves.
- Use only blocks actually observed in the same wave for the primary linked analysis. Do not impute a missing block from a different wave merely to enlarge the sample.
- Compare complete-case results with defensible missing-data sensitivities; report selection differences.

### 4.2 Primary shared-structure analysis

Use a block-balanced multiblock method (MFA or a clearly specified equivalent) only after each block has a defensible internal representation:

- categorical Background and qualitative Monthly items: MCA/FAMD geometry, preserving category meaning;
- continuous or derived probability features: weighted centering/scaling with documented CES weights;
- ordinal trust ratings: ordinal representation, with CFA/IRT results kept separate until measurement is supported.

Normalize each block by its own leading singular value/inertia before concatenation so that a block with more columns cannot dominate solely by size. Report the block contribution to every global axis, variable/category contributions, and correlations between block-specific projected scores.

A global axis is only a **shared statistical dimension** if at least two substantively distinct blocks contribute materially and reproducibly. It is not yet a latent psychological construct.

### 4.3 Complementary cross-block association analysis

Use regularized canonical correlation or partial least squares only as a sensitivity to the block-balanced MFA. Tune regularization within training data only. Compare against:
- country/context-only baseline;
- each single block separately;
- all blocks jointly.

Report out-of-sample canonical correlations or predictive gains, not training correlations alone. Avoid selecting a method or number of dimensions by maximizing in-sample fit.

### 4.4 Stability and transportability

- Stratified respondent-level split-half or bootstrap, preserving country composition.
- Temporal holdout using earlier waves for training and a later wave for testing; distinguish repeat respondents from new respondents.
- Leave-one-country-out validation, with no country indicator for the held-out country.
- Weighted and unweighted sensitivity, with the estimand and limitations stated.
- Axis matching by loading/contribution patterns; allow sign changes and assess rotations/subspace stability rather than comparing raw component numbers blindly.
- Report confidence intervals or bootstrap distributions for block contributions and cross-block associations where feasible.

## 5. Acceptance gates for a shared dimension

A candidate shared dimension may be described as a reproducible common statistical axis only if:
1. at least two distinct blocks contribute substantively, rather than one block carrying the axis;
2. the pattern is not driven by a single country, rare category, one wave or one weighting choice;
3. split-half/bootstrap and temporal stability are acceptable and quantified;
4. the dimension is interpretable without post-hoc relabelling or selective variable deletion;
5. its out-of-sample association or predictive value exceeds relevant block-specific/context-only baselines.

It may be called a **validated latent psychological construct** only with additional evidence:
- defensible reflective measurement specification;
- adequate absolute model fit and parameter diagnostics;
- convergent and discriminant validity;
- sufficient configural, metric and (where mean comparisons are intended) scalar/threshold invariance;
- reliability appropriate to the construct and item set.

No arbitrary universal cut-off substitutes for joint inspection of fit, residuals, parameter uncertainty, sample size and substantive theory.

## 6. Stop rules

Stop and report a block or dimension as not established when:
- the item universe, coding or construct meaning cannot be verified;
- categories are unsupported or sparse in relevant groups;
- fit is poor despite convergence;
- invariance fails and no defensible partial-invariance model was pre-specified;
- the result depends on one country, one cut-off, one small group or one post-hoc specification;
- out-of-sample performance does not beat the baseline;
- the construct cannot be distinguished from a nearby construct.

Do not respond to failure by silently merging categories, deleting inconvenient items, changing factor counts or inventing a composite score.

## 7. Architecture decision at this stage

The evidence currently supports a **modular, multidimensional empirical architecture**, not a single Psychobusiness factor:

1. economic perceptions and qualitative expectations;
2. subjective probability distributions, separating expected change from distributional uncertainty;
3. trust and social attitudes, keeping generalized and institutional trust distinct;
4. financial knowledge, separating objective correctness, Don't-know behaviour and self-assessment;
5. planning, risk and financial decision indicators;
6. socio-economic and country context as moderators/stratifiers, not psychological factors by default.

The ERPS uncertainty axis across price, home-price and income distributions is currently supported **within the probabilistic expectations block**. The first Background–Monthly block-balanced MFA (wave 81, N = 19,272) found only weak coupling on its first shared axis (projected-score r = 0.168 weighted; 0.191 unweighted); axes 2–5 were dominated by one block. No strong common Background–probability dimension is established by this pilot. Cross-block bridges B1–B4 remain hypotheses pending regularized CCA, permutation tests and independent holdout validation.

**No global index, household typology or causal psychological claim is authorized by this architecture gate.**


## 8. First empirical cross-block MFA result — wave 81

The first block-balanced MFA completed successfully in GitHub Actions run [48593858030](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48593858030). It links ten Background categorical indicators to six probability-derived Monthly features on 19,272 complete respondent records in eleven countries.

- The first five axes explain 19.24% of combined inertia.
- The first axis receives 29.7% of its variance from the Background block, 56.5% from the Monthly probability block and 13.8% from cross-block covariance.
- The Background–Monthly projected-score correlation on that axis is 0.168 weighted and 0.191 unweighted.
- Axes 2–5 are largely dominated by one block; their cross-block covariance shares are small or negative.
- The weighted and unweighted solutions are similar.

**Decision:** the two blocks remain modular. The first axis is a weak shared statistical component, not a common latent psychological factor. This does not negate the predictive associations already observed in the separate cross-block regressions; it means those associations do not collapse into a dominant shared axis in this MFA representation.

Report: [MFA Background–Monthly wave 81](psychobusiness_block_balanced_mfa_wave81.md).

The next gate is regularized canonical correlation with penalty tuning inside training data, test-set canonical correlations, within-country permutation tests, and comparison with country/context-only and single-block baselines. No common dimension will be named before that out-of-sample gate is passed.


## 9. Regularized CCA — first within-wave cross-block associations

The first country-adjusted regularized CCA completed in workflow [48594747444](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48594747444). It uses three country-stratified 70/30 respondent splits, weighted within-country centering learned from training data, ridge tuning within training data and 499 within-country permutations in each untouched test sample.

Two canonical associations generalize across all three partitions:
- weighted test canonical correlation median 0.258 (range 0.233–0.259) for component 1;
- weighted test canonical correlation median 0.175 (range 0.167–0.177) for component 2;
- both have permutation p ≤ 0.002 and Holm-adjusted p ≤ 0.006 in every split.

The same two associations appear without weights (median test correlations 0.282 and 0.185). A third component is very small and is not robust in the weighted analysis.

The first pattern links objective knowledge-item response profiles with the ERPS uncertainty features across prices, housing and income. The second links social-attitude/planning response patterns with a contrast between price/housing and income expectations. These are provisional statistical bridges; the four-item knowledge block still has KR-20 = 0.462, and no reflective latent construct is implied.

**Decision:** the CCA identifies two reproducible cross-block association patterns within wave 81, despite the weak shared axis in MFA. The result supports a modular architecture with multiple bridges, not one general Psychobusiness factor. The first two canonical associations have now been replicated on waves 73, 76 and 81. Weighted median test correlations are 0.273/0.179 (wave 73), 0.236/0.150 (wave 76) and 0.258/0.175 (wave 81); both first components remain significant in all three split replications per wave (p ≤ 0.002; Holm-adjusted p ≤ 0.006). The two-dimensional loading subspaces are highly congruent across waves (principal cosines: Background 0.937–0.975; Monthly 0.964–0.999). Individual axes redistribute somewhat at wave 76, so interpretation is based on the stable two-dimensional subspace, not on axis numbers alone.

**Decision:** retain two provisional cross-block statistical bridges with temporal stability evidence. They are not validated latent psychological factors. Leave-one-country-out validation, respondent/country bootstrap and discriminant validity remain required before substantive naming.

Detailed reports: [regularized CCA Background–Monthly wave 81](psychobusiness_regularized_cca_wave81.md) and [temporal CCA stability waves 73/76/81](psychobusiness_regularized_cca_temporal.md).


## 10. Institutional trust — ordinal CFA gate

The corrected threshold-first ordinal CFA completed in run [48593757423](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48593757423). The five institutional-trust items have high, stable standardized loadings (country ranges by item: 0.767–0.968; temporal ranges: 0.806–0.942).

The thresholds-plus-loadings model has acceptable approximate fit:
- across eleven countries: CFI scaled 0.99399, TLI 0.99866, RMSEA scaled 0.07394, SRMR 0.02851;
- across three disjoint wave-assignment groups (74, 77, 80): CFI scaled 0.99396, TLI 0.99824, RMSEA scaled 0.07791, SRMR 0.02925.

Temporal loading/threshold constraints do not worsen fit (ΔCFI +0.00038; ΔRMSEA −0.00572; WLSMV difference p = 0.329). Across countries, approximate fit changes are negligible (ΔCFI −0.00009; ΔRMSEA −0.00261), but the exact WLSMV test rejects strict equality (p = 1.22 × 10⁻³³). The unconstrained configural model also has a high scaled RMSEA (~0.316), despite favorable CFI/SRMR, so this remains a visible caveat.

**Decision:** retain institutional trust as a coherent, distinct ordinal measurement block; temporal comparability is encouraging, cross-country comparability is approximate rather than exact. Do not yet compare latent country means. Do not merge institutional trust with generalized trust (Background b4100). Residual dependence and split-half CFA checks remain.

Detailed report: [institutional trust ordinal CFA](monthly_wave80_trust_cfa_invariance.md).


## 11. Leave-one-country-out transport of CCA directions

The wave-81 leave-one-country-out workflow [48595757401](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48595757401) completed across all eleven countries. For each fold, the canonical directions and ridge penalty were learned on ten countries only; the held-out country's within-block marginal means were used only to center its test records, not to estimate cross-block covariance or directions.

For the first two components:
- weighted median test correlations: 0.244 and 0.179;
- all 11 countries have positive correlations for both;
- all 11 countries are significant after Holm correction at p < 0.05;
- the same result holds without weights (median 0.238 and 0.171; all 11 countries significant).

Structure congruence between each held-out country's test loadings and the pooled wave-81 pattern is high: median 0.974 and 0.967 for Background components 1–2, and 0.995 and 0.974 for Monthly components 1–2.

**Decision:** the two statistical bridges pass within-wave respondent holdout, temporal replication (73/76/81) and leave-one-country-out transport of within-country association. This is strong evidence that the relations are not merely between-country mean differences. Because the held-out country is centered using its own marginal block means, this is not prospective individual prediction without local calibration. It still does not establish causal mechanisms or reflective latent psychological factors.

Detailed report: [leave-one-country-out CCA wave 81](psychobusiness_loco_cca_wave81.md).

Remaining validation gates: split-half CFA and local residual diagnostics for institutional trust; bootstrap uncertainty for CCA structure; external replication beyond the CES panel; theoretical and discriminant validation before naming either bridge.


## 12. Leave-one-country-out validation across three waves

The matrix LOCO workflow [48596078524](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48596078524) repeated the 11-country exclusion design separately in waves 73, 76 and 81.

For the first two components, weighted median held-out-country correlations are:
- wave 73: 0.228 and 0.184;
- wave 76: 0.231 and 0.178;
- wave 81: 0.244 and 0.179.

The first component is positive and Holm-significant in all 11 countries in all three waves. The second is positive in all 11 countries and Holm-significant in 10/11, 10/11 and 11/11 countries, respectively. The unweighted sensitivity is similar. The third component remains weak and inconsistent.

**Decision:** the two statistical bridges pass repeated respondent holdouts, temporal replication and leave-one-country-out transport in all three waves. This is strong empirical support for two modular cross-block associations within the CES, not evidence of two universal reflective psychological traits. Held-out-country centering uses local marginal means, so the estimand is transport of within-country association, not prospective individual prediction without local calibration.

Report: [LOCO CCA across waves 73/76/81](psychobusiness_loco_cca_temporal.md).


## 13. Institutional trust — external-anchor validity

The wave-80 external-anchor audit [48596460570](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48596460570) used 19,268 complete linked records across eleven countries. Weighted within-country rank correlations between the five institutional-trust items and generalized trust (b4100) are consistently positive (r = 0.283–0.310; bootstrap intervals positive). Correlations with perceived income inequality (b4150) are much smaller and negative (r = −0.023 to −0.102).

**Decision:** the five institution-specific trust ratings remain separate observed variables. Their item-level associations with generalized trust are moderate, while those with perceived inequality are weak. The anchors are single observed items, not latent factors; this is not a full latent discriminant-validity test and does not establish a common reflective scale.

Report: [institutional trust external-anchor validity](monthly_wave80_trust_external_anchor_validity.md).


## 14. CFA confiance institutionnelle — décision finale

Le workflow initial [48595867070](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48595867070) a convergé, mais ses conclusions d'invariance ont été suspendues. Le workflow corrigé [48599386585](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48599386585) a appliqué l'identification ordinale Wu–Estabrook et estimé les modèles à un groupe. Les RMSEA robustes restent très élevés (médiane pays 0,287 ; temps 0,313 ; split-half 0,321), malgré des CFI/TLI élevés et des SRMR faibles. Le modèle réflexif unidimensionnel n'est donc pas accepté. Les cinq items restent séparés ; aucun score latent ni comparaison de moyennes nationales n'est autorisé.


## 15. Bootstrap des structures CCA — trois vagues

Le workflow [48598729686](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48598729686) a terminé 199 réplications par vague et par régime de pondération, sans échec. Les intervalles bootstrap 95 % des deux premières corrélations canoniques test sont entièrement positifs dans les vagues 73, 76 et 81, en pondéré comme en non pondéré. La troisième composante est faible et son intervalle pondéré recouvre zéro à chaque vague.

Après alignement des composantes à la structure de référence, les variables dominantes de connaissance et les dimensions probabilistes d'anticipation présentent des intervalles de structure cohérents et des fréquences de signe élevées. Les catégories secondaires restent plus incertaines et ne doivent pas servir à baptiser les ponts.

**Décision :** les deux ponts CCA passent désormais le bootstrap répondant/estimation, en plus des partitions holdout, de la réplication temporelle et du leave-one-country-out. Cette preuve est conditionnelle aux onze pays CES et à la partition externe ; les pays ne sont pas rééchantillonnés. Elle ne valide ni causalité ni facteurs psychologiques réflexifs.

Rapport : [validation bootstrap CCA](psychobusiness_cca_bootstrap_validation.md).


## 16. Décision finale sur la confiance institutionnelle et validation externe indépendante

Le workflow CFA corrigé [48599386585](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48599386585) a estimé les modèles à un facteur séparément. Le RMSEA robuste médian est de 0,287 entre les onze pays, 0,313 entre groupes temporels et 0,321 en split-half ; l'ajustement global est donc insuffisant malgré des CFI/TLI élevés et des SRMR faibles. Les résidus multigroupes sont modestes (maximum inférieur à 0,08), mais ne réparent pas ce défaut.

**Décision :** le facteur réflexif unique de confiance institutionnelle n'est pas accepté. Les cinq items restent cinq variables observées distinctes ; aucune moyenne latente, aucun classement national et aucun score psychologique commun ne sont autorisés. Les résultats d'ancrage externe antérieurs s'interprètent au niveau des items seulement.

En revanche, le pont « connaissances objectives ↔ incertitude anticipative » reçoit un soutien externe partiel indépendant. Le workflow NY Fed SCE [48600387689](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48600387689) établit des corrélations pondérées négatives entre numératie/littératie et l'IQR des anticipations d'inflation dans les deux périodes américaines. Le run de sensibilité [48601282449](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48601282449) confirme le signe après contrôle de la médiane anticipée Q9_cent50 et avec log(Q9_var) comme mesure alternative de dispersion ; les six coefficients alternatifs sont négatifs et leurs IC 95 % excluent zéro. Cette réplication concerne un analogue conceptuel de l'ERPS, non le ERPS CES exact, et ne valide pas la CCA entière.

Rapport : [validation externe NY Fed SCE](psychobusiness_nyfed_sce_external_bridge_validation.md). La validation externe de la confiance institutionnelle par ESS Round 11 reste en attente du fichier microdonnées authentique.
