# WPIV scientific freeze gate

## Automated stages
- France-only CES monthly sample.
- C1152 only from wave 31 onward; C1150 is never pooled with C1152.
- Probability points on 0-100 are converted to 0-1.
- Exclude and count missing/non-numeric/special values, values outside [0,100], sums outside 100 +/- 0.02 points, and non-positive weights.
- Individual uncertainty U_it is normalized Shannon entropy over ten C1152 bins.
- Group disagreement D_t^g is the weighted Jensen-Shannon gap H(weighted mean p) minus weighted mean individual H(p).
- Produce wave-level weighted mean U_it, median and SD of U_it, D_t^g, weighted bin shares, effective sample size and exclusion counts.
- Align France HICP annual inflation at t and t+12.
- Export aggregate wave-level reports only; no respondent identifiers or raw microdata.

## Estimation blocked pending scientific freeze
The repository contains competing outcome framings: config/outcome.yml specifies HICP at t+12, while the WPIV H1/H2 research framing describes spending expectations. Confirm the CES outcome item, forecast horizon, model ladder, macro controls, temporal split, and panel inference against the manuscript and questionnaire before estimating M0-M3. This gate prevents unsupported model choices and fabricated conclusions.

## Definitions
U_it = -sum_k p_ikt log(p_ikt) / log(10).
pbar_gt = sum_i w_it p_it / sum_i w_it.
D_t^g = H(pbar_gt) - sum_i w_it H(p_it) / sum_i w_it.

D_t^g is distributional disagreement, not a polarization index, causal effect, or network influence measure.
