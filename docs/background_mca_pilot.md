# Background MCA pilot — exploratory findings

**Workflow:** [GitHub Actions run 48570685970](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48570685970)  
**Artifact:** `psychobusiness-background-mca-pilot`  
**Method:** unweighted nominal MCA on ten Background attitude/financial-knowledge items; respondent coordinates are not exported.

## Sample and model

- Input Background records: 169,785.
- Complete cases on the ten active items: 165,882 (97.70%).
- Active variables: `b4010`, `b4020`, `b4050`, `b4100`, `b4150`, `b5010`, `b5020`, `b5030`, `b5040`, `b5050`.
- The four objective knowledge items use the official ECB answer key; “Don’t know” remains a separate category, while `-888` skip responses are excluded from the active matrix.
- The total MCA inertia is 4.10, matching the theoretical ((K-J)/J) check for 51 observed categories and 10 active variables.

| Dimension | Eigenvalue | Explained inertia | Cumulative |
|---|---:|---:|---:|
| 1 | 0.2249 | 5.48% | 5.48% |
| 2 | 0.1620 | 3.95% | 9.44% |
| 3 | 0.1331 | 3.25% | 12.68% |
| 4 | 0.1255 | 3.06% | 15.74% |
| 5 | 0.1105 | 2.70% | 18.44% |

## Variable contributions

| Active variable | Dim 1 | Dim 2 | Dim 3 | Dim 4 | Dim 5 |
|---|---:|---:|---:|---:|---:|
| `b5030` real-rate knowledge | 20.15% | 25.73% | 5.61% | 5.89% | 1.58% |
| `b5050` compound-interest knowledge | 17.78% | 6.06% | 0.43% | 12.89% | 1.29% |
| `b5020` compound-interest knowledge | 16.46% | 15.67% | 3.64% | 9.72% | 2.23% |
| `b5040` diversification knowledge | 13.68% | 23.96% | 4.39% | 2.75% | 1.11% |
| `b5010` self-assessed financial knowledge | 11.38% | 2.46% | 8.74% | 21.95% | 5.11% |
| `b4020` planning horizon | 8.24% | 4.65% | 16.04% | 11.20% | 5.29% |
| `b4100` trust attitudes | 5.53% | 9.96% | 21.21% | 10.39% | 24.28% |
| `b4150` perceived inequality | 2.41% | 1.81% | 28.15% | 11.61% | 27.90% |
| `b4050` risk attitudes | 3.33% | 6.83% | 5.15% | 8.90% | 2.87% |
| `b4010` financial decisions | 1.03% | 2.87% | 6.65% | 4.70% | 28.35% |

## Preliminary reading — not factor labels

1. The first two axes are dominated by the objective financial-knowledge items (`b5020`–`b5050`) and, importantly, their “Don’t know” categories. For example, the “Don’t know” categories of `b5030`, `b5020`, `b5050` and `b5040` are among the largest contributors to Dimension 1. The axis may therefore partly capture uncertainty/knowledge-response behaviour, not simply knowledge correctness.
2. Dimensions 3 and 5 receive larger contributions from trust (`b4100`), perceived inequality (`b4150`), planning horizon (`b4020`) and financial decisions (`b4010`). This is evidence that the Background block is not reducible to one financial-knowledge dimension.
3. The first five dimensions explain only 18.44% of total inertia. There is no dominant one-factor structure in this baseline.
4. Country centroids differ across dimensions. The pooled solution may partly reflect cross-country response patterns; within-country and country-stability checks are required.

## Next validation steps

- Refit MCA with “Don’t know” categories treated as missing, to determine how much the first axes depend on uncertainty responses.
- Fit a knowledge-only MCA and an ordinal sensitivity for ordered scales (`b4020`, `b4050`, `b4100`, `b4150`).
- Test split-sample and country-specific stability; inspect rare-category influence.
- Compare self-assessed knowledge (`b5010`) with objective item correctness without creating a composite score yet.
- Only after these checks should dimensions be described or named.

## Limits

This is a pilot on the Background module, not the full Psychobusiness model. It is unweighted because the released Background file contains no sampling weight. It does not establish measurement invariance, construct validity, causality, a score or clusters. The ordinal items were treated nominally in this first baseline.


## Sensitivity: exclude explicit “Don’t know” answers

A second MCA was fitted after removing explicit “Don’t know” responses from the active matrix (listwise deletion). This is a sensitivity analysis, not a preferred replacement:

| Statistic | DK retained (baseline) | DK excluded |
|---|---:|---:|
| Complete cases | 165,882 (97.70%) | 109,309 (64.38%) |
| Observed categories | 51 | 47 |
| First five dimensions, cumulative inertia | 18.44% | 18.27% |

The baseline's first axis is strongly influenced by the “Don’t know” modalities. When those responses are excluded:
- Dimension 1 remains dominated by objective knowledge items: `b5030` (22.5%), `b5040` (19.7%) and `b5020` (15.9%).
- Dimension 2 shifts toward trust (`b4100`, 23.6%), perceived inequality (`b4150`, 25.4%) and planning horizon (`b4020`, 18.7%).
- Dimension 3 is strongly influenced by self-assessed financial knowledge (`b5010`, 38.7%) and trust (`b4100`, 22.4%).

This supports the preliminary view that the Background block contains more than one empirical pattern: objective financial knowledge and a separate set of trust/inequality/planning responses. The similar first-five inertia (18.44% vs 18.27%) suggests the broad multidimensional structure is not solely an artefact of the “Don’t know” categories. However, excluding “Don’t know” removes 34% of the sample and may create selection bias; both scenarios must be retained for interpretation.

The paired baseline/sensitivity artifact is available from [GitHub Actions run 48571024837](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48571024837).


## Objective knowledge versus self-assessment

A separate item-level psychometric audit used the four official objective answer keys and compared them with `b5010` self-assessed knowledge. The analysis is unweighted and includes 168,185 respondents (99.06% of the Background file) with valid self-assessment and all four valid item responses; “Don’t know” scores zero on the 0–4 correct-count but is also reported separately.

- KR-20 for the four binary correct/incorrect items: **0.462**.
- Corrected item–rest correlations: `b5020` 0.277; `b5030` 0.333; `b5040` 0.288; `b5050` 0.170.
- Pairwise phi correlations range from 0.109 to 0.278: positive but modest associations.
- Spearman correlation between self-assessed knowledge (`b5010`) and the 0–4 correct-count: **0.204** overall; country-specific correlations are positive and range from 0.141 to 0.277.

| Self-assessment | Respondents | Mean correct answers (0–4) | Accuracy among attempted items |
|---|---:|---:|---:|
| Not knowledgeable | 13,438 | 1.84 | 65.45% |
| More or less knowledgeable | 78,297 | 2.42 | 71.36% |
| Knowledgeable | 59,491 | 2.70 | 73.06% |
| Very knowledgeable | 16,959 | 2.78 | 73.00% |

The association is positive but modest, with a plateau between “Knowledgeable” and “Very knowledgeable”. This supports analysing objective knowledge and self-perceived knowledge as related but distinct observed dimensions. KR-20 is not strong enough to justify treating the four items as a validated unidimensional scale without further item analysis. In particular, `b5050` has the weakest item–rest correlation and should be examined for difficulty, discrimination and country stability.

The aggregate diagnostics are available from [GitHub Actions run 48571219249](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48571219249). No respondent-level scores are exported.


## Country and split-half stability — completed

**Workflow:** [GitHub Actions run 48574138020](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48574138020)  
**Artifact:** `psychobusiness-background-mca-stability`  
**Seed:** `20261210`

The stability workflow successfully refitted the same ten-variable, 51-category nominal MCA independently in each of the 11 countries, and in two reproducible halves stratified by country. All 13 refits completed; the pooled complete-case sample remains 165,882.

### Inertia stability

| Sample | N | First five dimensions, cumulative inertia |
|---|---:|---:|
| Pooled | 165,882 | 18.44% |
| Austria | 10,019 | 19.31% |
| Belgium | 11,373 | 19.12% |
| Germany | 23,615 | 19.28% |
| Greece | 13,167 | 18.20% |
| Spain | 22,271 | 18.51% |
| Finland | 10,051 | 18.69% |
| France | 23,890 | 18.43% |
| Ireland | 11,249 | 18.51% |
| Italy | 19,947 | 18.77% |
| Netherlands | 10,437 | 19.76% |
| Portugal | 9,863 | 18.55% |
| Split half A | 82,936 | 18.45% |
| Split half B | 82,946 | 18.45% |

The first-five cumulative inertia is tightly grouped across countries (18.20–19.76%). The two stratified halves reproduce it almost exactly. The total inertia identity (4.10) passed in every fit.

### Stability of variable-contribution profiles

The correlation between pooled and country-specific variable-contribution profiles, comparing the same numbered axis, is high for the first axis (0.949–0.996) and generally high for axes 2 and 3, with some country variation. Later axes are less stable: same-numbered axis-4 correlations range from -0.583 to 0.923; axis 5 ranges from 0.707 to 0.964. In Finland, the best-matched axis-4 profile correlation is 0.759, indicating that the low same-numbered correlation partly reflects axis reordering rather than complete absence of a similar profile. Portugal also shows weaker same-numbered alignment for axis 3 (0.647), improving to 0.793 when matched to the best axis.

For the two stratified halves, same-numbered contribution-profile correlations range from 0.994 to 1.000 across the first five dimensions. This is strong evidence that the pooled descriptive contribution structure is not an artefact of one random half-sample.

### Interpretation and decision

1. **Retain the pooled MCA as a reproducible exploratory map.** Its inertia spectrum and variable-contribution profiles reproduce strongly under a stratified split-half test.
2. **Treat the first three axes as more stable descriptive patterns than axes 4–5.** The first axis is especially consistent across countries; axis 2 and 3 are broadly similar but not identical.
3. **Do not impose common country factor labels yet.** Separate MCA axes can reorder, and contribution-profile correlations are not formal measurement-invariance tests.
4. **Do not derive a Psychobusiness score or clusters from this result.** The analysis remains unweighted, nominal, and exploratory; it does not demonstrate construct validity or individual-level score reliability.
5. The pooled pattern continues to show objective knowledge items as major contributors to the first axes, while trust, perceived inequality, planning and financial decisions contribute more to later axes. Country-level differences, especially on later axes, must remain visible in subsequent modelling.

The full country-specific and split-half diagnostics are in the aggregate JSON artifact from the workflow above. No respondent-level coordinates or scores were exported.
