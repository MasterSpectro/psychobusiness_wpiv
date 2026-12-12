# Pre-submission audit plan — both Psychobusiness manuscripts

**Reference:** Note_avant_soumission_v2.docx supplied by the author.
**Branch:** research/psychobusiness-multivariate-validation
**Opened:** 11 December 2026
**Status:** audit opened; neither manuscript is cleared for submission.

## Governing rule

A task is marked **verified** only when the relevant manuscript statement is traced to a reproducible script and a result artifact (or an independently checked bibliographic/publisher record). A corrected label or narrative summary is not a substitute for a fresh calculation. No result is to be inferred from a p-value alone when the requested coefficient or uncertainty interval is required.

## A. Mandatory pre-submission requirements

| ID | Requirement | Target / evidence | Initial status |
|---|---|---|---|
| M1 | Make research code accessible (public repository or archived release with DOI). | Repository visibility, licence, README, release/archive and persistent DOI if used. | **Open** — repository is currently private according to the supplied note; public access/DOI not yet verified. |
| M2 | Attach Article 2 annexes: descriptive statistics, complete structural correlations, and identifier crosswalk. | Annex files committed and explicitly cited from Article 2; verify disclosure/privacy and reproducibility. | **Open** — files and manuscript references require a complete inventory and consistency check. |
| M3 | Complete highlighted declarations: funding, competing interests, AI use, code link. | Both manuscripts' declarations and target journal instructions. | **Open** — author confirmation is required for factual declarations; do not invent funding or conflict statements. |
| M4 | Send a copy of the work to the ECB CES team as required by CES conditions. | Official CES terms, recipient/contact and dated transmission record. | **Open** — requirement noted; transmission not evidenced. |
| M5 | Choose a suitable journal for Article 2 in French or translate it into the target journal's language. | Journal scope, language policy and author guidelines; author decision. | **Open**. |

## B. Reviewer-objection analyses

### Article 1 — WPIV

| ID | Required analysis | Acceptance evidence | Initial status |
|---|---|---|---|
| A1.1 | Re-estimate international cohorts excluding France. | Same specification and comparable sample definitions; report cohort composition, N, coefficients, SEs/CIs and p-values; explain whether France was in the prior cohort. | **Open** — existing international cohorts include France; no France-excluded result is verified in the reviewed reconciliation. |
| A1.2 | Estimate a separately labelled sensitivity excluding or trimming the −100/+100 endpoints. | Pre-specified rule, counts excluded by variable, same-sample comparison where feasible, coefficient/SE/CI/p-value table; retain original untrimmed primary model. | **Open** — endpoints remain in primary summaries; sensitivity not verified. |
| A1.3 | Report the unweighted coefficient for individual uncertainty, not only its p-value. | Exact coefficient, SE, CI, p-value, N and specification, traced to model output and manuscript. | **Verified** — run 48654085370, artifact `wpiv-audit-reports/20261210T214202Z/unweighted_sensitivity.json`; M2 unweighted: β = −0.3483, respondent-clustered SE = 0.1575, 95% Wald CI [−0.6570, −0.0396], p = 0.0270, N = 140,352. Manuscript updated 12 Dec 2026. |

### Article 2 — Psychobusiness multivariate

| ID | Required analysis | Acceptance evidence | Initial status |
|---|---|---|---|
| A2.1 | Show sensitivity of canonical components to the regularization-penalty grid. | Component correlations, loadings/structure stability and selected penalties across a pre-specified grid or nested validation; avoid selecting on the test data. | **Open** — current analysis reports a grid and selected penalties, but a full sensitivity report is not yet verified. |
| A2.2 | Add standard errors / confidence intervals for the total SCE score. | Exact score construction, sample definition, variance/SE method (design/bootstrap as appropriate), uncertainty interval and reproducible output. | **Open** — not evidenced in the reviewed manuscript/reconciliation. |

## C. Cross-manuscript and reproducibility audit

| ID | Check | Acceptance evidence | Initial status |
|---|---|---|---|
| C1 | Cell-by-cell audit of every numerical statement, table and figure in Article 1. | Traceability matrix: manuscript location → script → run/artifact → exact output field. | **Open** — baseline reconciliation exists, but a complete cell-by-cell matrix remains to be built. |
| C2 | Audit every numerical statement, table and figure in Article 2. | Same traceability matrix, including CCA, bootstrap, LOCO, MFA/MCA, CFA, predictive transfer and SCE bridge. | **Open**. |
| C3 | Reconcile all annexes with the manuscript and ensure all cited annexes exist. | Annex inventory and cross-reference check. | **Open**. |
| C4 | Verify references, years, titles, page ranges and DOI/ISBN against publisher or institutional records. | Bibliographic verification log; never invent a DOI for a DOI-free book/report. | **In progress** — previous review records several checks, but final reference-by-reference proof is still needed. |
| C5 | Remove execution logs and repeated workflow narratives from article bodies while retaining reproducibility records in the repository. | Final manuscript review. | **In progress** — prior writing-pack review says logs/repetitions were removed; verify final versions. |
| C6 | Harmonize definitions and terminology across both manuscripts, particularly uncertainty, disagreement, MAM, ERPS, CCA and the scope of Psychobusiness claims. | Cross-manuscript terminology matrix and final read-through. | **In progress** — reconciliation document exists; final pass required. |
| C7 | Verify data-use conditions, attribution, privacy, code licence and data availability statements. | Official CES conditions and repository documentation. | **Open**. |

## D. Known evidence and cautions at audit opening

- Article 1 is a working empirical manuscript. The latest full WPIV pipeline run inspected in the repository reconciliation is GitHub Actions run 48654085370; the French M0–M3 complete-case sample is reported as N = 140,352 and 13,475 respondents.
- Article 1's M3 descriptive appendix says its numeric summaries were carried forward from artifact 16456871787; a later regeneration attempt failed before job execution. The corrected JSON is explicitly a metadata-corrected summary, not a fresh raw-microdata calculation. Do not call it a fresh recalculation.
- The Article 1 primary French result does not support H1/H2 robustly under the stated weighted specification. International estimates are exploratory and must remain distinct from the French reference result.
- The difference-GMM diagnostic has documented limitations and is not a like-for-like correction of the primary weighted fixed-effects estimand.
- Article 2 is explicitly exploratory and is not a final psychometric validation. Its one-factor reflective trust model was not accepted under the primary ordinal CFA fit; do not describe the framework as a validated general psychological scale.
- The SCE external bridge is partial conceptual corroboration, not an exact replication of the CES canonical-correlation analysis.
- The supplied pre-submission note states that its numerical review did not inspect the calculation outputs. Therefore every objection above must be checked against actual source outputs before being marked closed.

## E. Execution order

1. Inventory scripts, workflows, artifacts, annexes and manuscript cross-references.
2. Resolve the five reviewer-objection analyses (A1.1–A2.2), with reproducible outputs and documented deviations.
3. Build the numerical traceability matrices for both manuscripts (C1–C2).
4. Complete the Article 2 annex package (M2/C3).
5. Verify bibliography, declarations, code/data availability and CES conditions (M1/M3/M4/C4/C7).
6. Perform journal-style, language and terminology review; obtain the author's decisions where required (M5/C5/C6).
7. Only then decide whether to freeze the manuscripts and submit.

## F. Status policy

Use only these labels: **Open**, **In progress**, **Verified**, **Blocked — author input**, **Not applicable**. Record the evidence path, run/artifact identifier, and date whenever a status changes to Verified. Do not mark a task complete merely because a manuscript mentions it.