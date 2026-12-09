# WPIV — Frozen empirical protocol and audit trail

This implementation follows WP_IV_Protocole_Empirique_CES_v0_2.docx.

- Harmonize C1150 (waves <=30) and C1152 (waves >=31) to six common bins.
- Individual uncertainty U_it = -sum(q_ikt ln q_ikt)/ln(6).
- Group disagreement D_g_t = weighted standard deviation of C1120 within France x B7040_QUINTILE x wave.
- Compute group mean and D_g_t leave-one-out for each respondent to avoid mechanical self-inclusion.
- Confirmatory group cells require effective N >= 100.
- Outcome is C6120 at t+1, a household spending expectation, not realized spending.
- M0 baseline C6120_it and controls plus respondent and wave fixed effects; M1 adds C1120; M2 adds U_it; M3 adds leave-one-out group mean C1120 and leave-one-out D_g_t.
- Cluster standard errors by respondent; two-way respondent/wave clustering is a sensitivity.
- Temporal holdout reserves the last 12 waves; random splits are prohibited.
- C6020 at t+12 is secondary and conditional on panel continuity.
- Other countries are deferred until French results and measurement comparability are validated.

No raw respondent-level microdata or respondent identifiers are exported. The outputs contain aggregate wave and model summaries only.
