# Cross-block country heterogeneity — wave 81

**Workflow:** [GitHub Actions run 48581615318](https://github.com/Spectro-Etonam01/psychobusiness_wpiv/actions/runs/48581615318)  
**Artifact:** `psychobusiness-cross-block-country-heterogeneity`  
**Method:** within-country weighted midrank Spearman correlations between selected Background predictors and wave-81 probability-derived expectation outcomes.

## Sample

The diagnostic contains 19,491 complete linked respondents across all 11 countries. Country Ns range from 925 to 3,248. Predictors are the four-item objective financial-knowledge correct count, generalized social trust (`b4100`, 0–10), and agreement with the perceived-inequality statement (`b4150`, 1–7): “Differences in income in the country you currently live in are too large”. Outcomes are MAM price expected change and ERPS uncertainty for prices, home prices and income.

## Country-specific patterns

| Country | N | Knowledge × price ERPS | Knowledge × income ERPS | Trust × price MAM | b4150 response × price MAM |
|---|---:|---:|---:|---:|---:|
| AT | 1,111 | -0.044 | 0.005 | -0.163 | 0.222 |
| BE | 991 | -0.082 | -0.052 | -0.102 | 0.085 |
| DE | 3,116 | 0.056 | 0.097 | -0.139 | 0.078 |
| EL | 925 | -0.108 | -0.053 | -0.139 | 0.276 |
| ES | 3,248 | -0.063 | -0.023 | -0.094 | 0.106 |
| FI | 960 | -0.113 | -0.000 | -0.097 | 0.197 |
| FR | 3,084 | 0.036 | 0.082 | -0.073 | 0.103 |
| IE | 1,015 | -0.087 | -0.044 | -0.106 | 0.139 |
| IT | 3,128 | -0.030 | -0.000 | -0.060 | 0.179 |
| NL | 955 | 0.002 | 0.064 | -0.123 | 0.048 |
| PT | 958 | -0.193 | -0.158 | -0.073 | 0.113 |

### What is stable and what is not

- **Generalized trust and price expectations:** the within-country correlation between `b4100` and the MAM price expectation is negative in all 11 countries (range -0.163 to -0.060). This is the most directionally consistent relationship in this diagnostic.
- **Agreement that income differences are too large and price expectations:** the correlation is positive in all 11 countries (0.048 to 0.276). Stronger agreement with the normative inequality statement is associated with a higher MAM price-expectation approximation. This remains an association, not evidence that perceived inequality causes inflation expectations.
- **Objective knowledge and uncertainty:** the knowledge-count correlation with price ERPS is negative in 8 of 11 countries and positive in 3; with income ERPS it is negative in 7 and positive in 4. Home-price ERPS is also mixed. The association is therefore not universal across countries.
- The pooled weighted rank correlations differ from some within-country patterns. This is a warning that cross-country composition can mask or reverse within-country relationships; pooled correlations should not replace country-stratified analysis.

## Decision

Country heterogeneity is material. Retain generalized trust × price expectation as a promising cross-country descriptive association for formal adjusted testing. Treat knowledge × uncertainty as heterogeneous and investigate country moderation rather than impose one common slope. The exact `b4150` wording is verified against the ECB Microdata Guide; interpret the scale as stronger agreement that income differences are too large.

These are weighted rank correlations, not causal effects or country-level significance tests. They do not fully account for the CES sampling design and are not a substitute for a multilevel model with appropriate survey-design inference.
