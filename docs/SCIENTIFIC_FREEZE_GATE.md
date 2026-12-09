# WPIV — Frozen empirical protocol and audit trail

This implementation follows `WP_IV_Protocole_Empirique_CES_v0_2.docx`.

## Measurement and sample

- France-only monthly CES sample, waves 4–81 (April 2020–September 2026).
- C1150 is used through wave 30; C1152 from wave 31 onward.
- Both instruments are harmonized into six common inflation-probability bins before entropy is calculated.
- Individual uncertainty: (U_{it}=-\sum_{k=1}^{6}q_{ikt}\ln(q_{ikt})/\ln(6)).
- Group disagreement: WGT-weighted standard deviation of C1120 within France × B7040_QUINTILE × wave.
- Group mean and group standard deviation are recomputed leave-one-out for every respondent.
- Confirmatory group cells require effective N ≥ 100.
- Primary outcome: C6120 at the next consecutive monthly wave (t+1), an expectation rather than realized spending.
- Secondary outcome: C6020 at t+12, a retrospective self-report, never substituted for C6120.

## Frozen model ladder

- M0: C6120_it + C3010 + C3110 + income quintile + age-group indicators + respondent FE + wave FE.
- M1: M0 + C1120_it.
- M2: M1 + U_it.
- M3: M2 + leave-one-out group mean C1120 + leave-one-out D_g_t.

H1 is evaluated in the individual complete-case sample. H2/M3 is evaluated in the sample with eligible quintile-wave group statistics. WGT is used as an analytical weight; standard errors are clustered by respondent. Two-way respondent/wave clustering and unweighted estimates are sensitivity checks. The final 12 predictive-origin waves are reserved for temporal holdout; random splitting is prohibited.

## Background and secondary measures

- The background module is linked internally by A0010/A0020. It provides gender, household size, education, B4050 risk attitude and B4100 trust.
- Gender, education and household size are time-invariant in the background file and are absorbed by respondent fixed effects.
- B4050/B4100 are used only in exploratory respondent-level Spearman correlations.
- EMP_STATUS is a categorical post-wave-32 sensitivity only; it is not extrapolated to earlier waves.
- Leave-one-out weighted IQR and leave-one-out weighted MAD are estimated in separate M3 alternatives; each has weighted and unweighted specifications. MAD uses the full-cell weighted median as a fixed center while excluding the respondent from the weighted absolute-deviation distribution.
- Cross-country replication is deferred until French results and measurement comparability are validated.

## Latest validated result (workflow run 48301690932)

- 231,240 French monthly records; 15,110 respondents; 78 waves.
- 218,540 valid probability allocations; 12,700 excluded allocations.
- Background module matched 100% of monthly records.
- Complete-case M0–M3 sample: 140,352 observations.
- H1: weighted coefficient on U_it = −0.2549, p = 0.154.
- H2: weighted coefficient on D_g_t = +0.00750, p = 0.802.
- Joint Wald test: χ²(2) = 2.096, p = 0.351.
- Unweighted H1 is significant (p = 0.027), indicating sensitivity to weighting; H2 remains insignificant.
- Twelve-wave holdout shows no material predictive improvement from M3 over M0.
- Alternative M3, LOO weighted IQR: weighted coefficient +0.0225 (p = 0.583); unweighted +0.0150 (p = 0.664).
- Alternative M3, LOO weighted MAD: weighted coefficient +0.0982 (p = 0.250); unweighted +0.1280 (p = 0.086). Neither alternative supports H2 at the 5% level.
- C6020 t+12 secondary models and post-wave-32 employment-status sensitivity do not show significant U_it or D_g_t coefficients.

These are conditional associations, not causal effects. The current evidence does not support H1 or H2 robustly in the French primary specification.

## Data protection and outputs

No raw respondent-level microdata, respondent identifiers or row-level panel files are exported as workflow artifacts. Outputs contain aggregate wave statistics, model coefficients, audit metadata and diagnostics only.


## Quarterly labour-market extension (secondary, non-confirmatory)

The ECB CES microdata guide distinguishes the quarterly employment recode `EMP_STATUS_Q` from the monthly `EMP_STATUS` variable. The quarterly recode is available from wave 10 (October 2020): 1 employed, 2 unemployed, 3 retired, 4 other. The associated job-probability questions refer to the next three months:
- `Q2302`: probability (0–100) of finding an acceptable job, asked of respondents whose underlying employment response is unemployed (recoded `EMP_STATUS_Q=2`).
- `Q2352`: probability (0–100) of losing the current job, asked of respondents whose underlying employment response is employed (recoded `EMP_STATUS_Q=1`).

These outcomes are analysed separately in their eligible populations. The implementation links quarterly records to monthly `U_it` and `D_g_t` only by exact `A0010 × A0030` keys; it does not carry forward, interpolate, or choose a nearest month. It uses `WGT_Q`, respondent and wave fixed effects, and respondent-clustered standard errors. Results are secondary/exploratory and are not substituted for H1/H2 or interpreted as realised job transitions, causal effects, or official unemployment rates. The workflow downloads quarterly 2020–2025 files from the ECB; the 2026 quarterly file is included in the repository. The output reports file hashes, wave coverage, exact-match rate, sample sizes and aggregate coefficients only. The first completed weighted respondent-clustered run returned N=3,001 (1,301 respondents) for Q2302 and N=41,167 (10,717 respondents) for Q2352. In M3, Q2302 coefficients were U_it −1.880 (p=.660), mu_loo −0.099 (p=.975), and D_loo −0.455 (p=.700); Q2352 coefficients were U_it +0.046 (p=.955), mu_loo +0.380 (p=.383), and D_loo +0.0069 (p=.956). None is statistically significant. Weighted/unweighted and two-way-clustered sensitivity estimates are being validated separately.

Codebook references: ECB CES Microdata Guide, EMP_STATUS_Q (p. 156), Q2302 (p. 178), Q2352 (p. 179), 23 October 2026 release.

## Quarterly extension — validation gate (secondary only)

The quarterly module is exploratory and does not change the confirmatory monthly hypotheses or frozen M0–M3 primary sample.

- Q2302 is restricted to EMP_STATUS_Q = 2 (unemployed); Q2352 is restricted to EMP_STATUS_Q = 1 (employed).
- Both probability outcomes must be in [0, 100] and are estimated separately.
- Link quarterly and monthly records only on exact A0010 × A0030 keys. No nearest-wave match, interpolation or forward-fill is permitted.
- Use WGT_Q for the weighted specification and report the same complete-case sample in the unweighted sensitivity.
- Estimate M0–M3 with respondent and wave fixed effects. Report both respondent-clustered and respondent-plus-wave two-way-clustered inference for weighted and unweighted estimates.
- Report eligible counts before complete-case restrictions, final N, unique respondents, waves, repeated respondents, singleton respondents, and the number of respondents with within-person variation in the outcome, U_it and D_g_t.
- The minimum execution gate is 100 complete-case observations, 30 respondents and 4 waves. Passing this mechanical gate is not, by itself, evidence of adequate within-person identification; panel-support diagnostics must be reviewed.
- A quarterly model failure must be recorded at model/specification level and must not silently be represented as an estimated result.
- The last historical monthly CI artifact does not validate the quarterly extension. The quarterly section remains preliminary until a fresh successful workflow artifact reproduces the estimates and diagnostics.

Interpret Q2302/Q2352 only as subjective three-month probabilities conditional on current employment status. Do not describe them as realised transitions, causal effects or official unemployment rates.


## Cross-country CES replication — comparability gate

The first international replication stage is an aggregate-only comparability audit. It does not alter or replace the frozen French primary analysis.

The ECB CES initially covered Belgium, Germany, Spain, France, Italy and the Netherlands from 2020. Ireland, Greece, Austria, Portugal and Finland entered the survey in 2022. The replication therefore pre-specifies two cohorts: the initial six countries from wave 4, and all eleven countries from wave 28 (April 2022), when the expanded sample is available. The cohort definitions and mapping are recorded in `config/cross_country_spec.yml`.

The inflation-probability instruments are common across countries but changed over time: C1150 (eight bins) was used through wave 30; C1152 (ten bins) replaced it in wave 31. The six-bin harmonisation must preserve the same ordered intervals for all countries. Each respondent-wave record must be keyed by country × respondent ID × wave to prevent accidental cross-country ID collisions.

The ECB guide defines B7040_QUINTILE from weighted household-income distributions at the country and wave level. Therefore, all group statistics must be calculated within country × wave × income-quintile cells. Pooling the same quintile label across countries would be invalid. The monthly WGT weight is retained; country-specific estimates must be reported alongside any population-weighted pooled estimate. A pooled model must account for country-specific wave conditions and test coefficient heterogeneity rather than assuming identical effects across countries.

The current CI stage only audits coverage, native probability-grid validity, weights, income-quintile availability, key uniqueness and complete-core-variable availability. It must not estimate pooled cross-country WPIV effects until these comparability gates pass. No respondent IDs or row-level records may be exported.

### Effective-N support definitions

- The primary D_gt measurement-cell effective N is calculated only from valid C1120 values (within the CES response range), positive WGT and valid country-wave B7040_QUINTILE. It must not be restricted by C6120, probability-grid validity or model controls, because those variables do not define the C1120 dispersion measure.
- A separate joint-core support diagnostic additionally requires a valid native C1150/C1152 probability grid, current-wave C6120, C3010, C3110 and age group. This is a diagnostic for the potential joint U_it/D_gt model sample, not the exact M3 complete-case sample: exact next-wave C6120 linkage and attrition must be audited in the respondent panel before estimation.
- The effective-N threshold of 100 applies to the D_gt measurement cells. Report joint-core support separately; do not conflate the two denominators or infer cross-country model readiness from the measurement audit alone.
