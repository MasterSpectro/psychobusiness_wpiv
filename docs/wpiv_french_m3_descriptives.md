# Descriptive statistics — French WPIV M3 complete-case sample

**Workflow:** [48648410464](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48648410464)  
**Artifact:** `wpiv-french-m3-descriptives` (JSON)  
**Script:** `analysis/wpiv_m3_descriptives.py`  
**Status (11 December 2026):** this human-readable report and the source script now use the official ECB labels for C6120, C3010 and C3110. Numeric summaries are carried forward unchanged from the verified 140,352-observation M3 artifact (run [48648410464](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48648410464), artifact 16456871787); no new respondent-level calculation is claimed. GitHub Actions run [48704819036](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48704819036) ended in failure on attempt 4; the job record contains no completed steps and its logs are not retrievable. A runner/startup problem is suspected, but the exact platform cause is not independently confirmed. The original workflow JSON artifact therefore remains stale in its variable-label metadata. A corrected machine-readable summary has now been committed as [wpiv_french_m3_descriptives_corrected.json](wpiv_french_m3_descriptives_corrected.json); it preserves the verified numeric summaries and corrects the official variable labels, but is explicitly not a fresh raw-microdata workflow artifact. This Markdown appendix remains the authoritative full descriptive narrative pending a fresh workflow run.

## 1. Estimation sample

| Measure | Value |
|---|---:|
| Respondent-wave observations | 140,352 |
| Distinct respondents | 13,475 |
| Predictor waves | 77 (4–80) |
| Mean observations per respondent | 10.42 |
| Median observations per respondent | 8 |
| Minimum / maximum observations per respondent | 1 / 43 |
| Sum of WGT | 2,449,684,092.29 |

The raw French monthly coverage spans waves 4–81 (78 waves). The M3 estimation sample uses origin waves 4–80 because each observation requires a valid outcome at the next consecutive wave, t+1.

## 2. Continuous and ordinal variables

All statistics below are calculated on the same 140,352 observations. WGT-weighted values use the CES monthly respondent weight. The weighted SD is the square root of the weighted population variance; weighted quantiles use the empirical weighted distribution.

| Variable | Unweighted mean | Unweighted SD | Unweighted median [Q1; Q3] | WGT mean | WGT SD | WGT median [Q1; Q3] |
|---|---:|---:|---:|---:|---:|---:|
| C6120(t+1), expected household spending change over the next 12 months | 2.390 | 7.997 | 0.000 [0.000; 4.300] | 2.301 | 7.933 | 0.000 [0.000; 4.000] |
| C6120(t), expected household spending change over the next 12 months (lagged outcome control) | 2.463 | 8.118 | 0.000 [0.000; 5.000] | 2.369 | 8.113 | 0.000 [0.000; 4.500] |
| C1120(t), point inflation expectation | 4.056 | 6.291 | 2.500 [1.000; 5.000] | 3.969 | 6.238 | 2.500 [1.000; 5.000] |
| U_it, normalized six-bin Shannon entropy | 0.293 | 0.283 | 0.279 [0.000; 0.510] | 0.293 | 0.285 | 0.279 [0.000; 0.516] |
| μ_g,−i,t, leave-one-out group mean | 3.892 | 1.159 | 3.667 [3.016; 4.584] | 3.867 | 1.152 | 3.652 [3.007; 4.577] |
| D_g,−i,t, leave-one-out group SD | 6.682 | 1.957 | 6.348 [5.265; 7.820] | 6.720 | 1.964 | 6.393 [5.285; 7.867] |
| C3010, own household financial situation over the past 12 months | 2.629 | 0.855 | 3.000 [2.000; 3.000] | 2.655 | 0.845 | 3.000 [2.000; 3.000] |
| C3110, expected own household financial situation over the next 12 months | 2.687 | 0.850 | 3.000 [2.000; 3.000] | 2.714 | 0.848 | 3.000 [2.000; 3.000] |

The spending-expectation variables C6120(t+1) and C6120(t) have observed minima and maxima of −100 and +100. U_it ranges from 0 to 0.99846. The large endpoint values in C6120 and C1120 are retained as recorded in the CES; they should be discussed as a feature of the response scale and checked in robustness analyses, not silently winsorized.

## 3. Categorical controls

| Category | N | Unweighted share | WGT share |
|---|---:|---:|---:|
| Income quintile 1 | 23,986 | 17.09% | 18.34% |
| Income quintile 2 | 26,628 | 18.97% | 19.93% |
| Income quintile 3 | 26,701 | 19.02% | 19.52% |
| Income quintile 4 | 30,145 | 21.48% | 21.31% |
| Income quintile 5 | 32,892 | 23.44% | 20.89% |
| Age 18–34 | 22,855 | 16.28% | 21.20% |
| Age 35–49 | 56,782 | 40.46% | 32.08% |
| Age 50–70 | 45,434 | 32.37% | 27.41% |
| Age 71+ | 15,281 | 10.89% | 19.31% |

## 4. Official variable definitions and interpretation\n\nThe ECB Microdata Guide defines C6120 as the open-ended expectation for household spending over the next 12 months; C3010 as the household's financial situation over the past 12 months; and C3110 as the household's expected financial situation over the next 12 months. These are household-finance measures, not a measure of the respondent's assessment of the current national economic situation. The descriptive labels and script have been aligned to these definitions (European Central Bank, 2026a).\n\n## 5. Interpretation and limitations

- These are descriptive statistics for the M3 complete-case sample, not the entire 231,240-record French CES file.
- WGT-weighted summaries are not full design-based standard errors.
- The panel is unbalanced: respondents contribute between 1 and 43 observations (median 8).
- The outcome is the next-wave expectation of household spending change, not realized spending.
- The extreme −100/+100 responses are retained in the primary descriptive table. Any trimming or winsorization must be a separately labelled sensitivity analysis.
- No respondent-level observations or identifiers are exported.
