# WP IV — CES data audit and harmonisation

## Protocol reference
The binding empirical specification is `WP_IV_Protocole_Empirique_CES_v0_2.docx` (pre-protocol v0.2, December 2026).

## Repository inventory
The repository currently contains monthly CES files for 2022, 2023, 2024, 2025 and 2026, the 2026 quarterly file, the background file, CES metadata workbooks and France HICP annual-rate data. The 2020–2021 monthly files specified by the protocol are not currently present in this repository and must be retrieved from the official ECB CES source or excluded with an explicit coverage limitation. No claim of full April 2020–September 2026 coverage is permitted until those files are audited.

## Confirmed variable schema
Monthly files expose A0010 respondent ID, A0020 country, A0030 wave, WGT, C1120, C1150_1–8, C1152_1–10, C6120, C6020, C3010, C3110, B7040_QUINTILE, age and EMP_STATUS. EMP_STATUS harmonisation begins at wave 32 and is not used as a full-period main control.

## Probability instrument break and six-bin harmonisation
C1150 applies through wave 30 (June 2022); C1152 applies from wave 31 (July 2022). The protocol requires harmonisation to six common bins:

| Harmonised scenario | C1150 | C1152 |
|---|---|---|
| Strong decline <= -4% | 7+8 | 8+9+10 |
| Decline -4 to -2% | 6 | 7 |
| Slight decline -2 to 0% | 5 | 6 |
| Slight increase 0 to +2% | 4 | 5 |
| Increase +2 to +4% | 3 | 4 |
| Strong increase >= +4% | 1+2 | 1+2+3 |

The six-bin entropy is U_it = -sum(q_ikt log q_ikt)/log(6). The allocation must be complete, nonnegative, within 0–100 and sum to 100 within ±1 point. Incomplete allocations are not reallocated.

## Group disagreement
D_g_t is the WGT-weighted standard deviation of C1120 within France x B7040_QUINTILE x wave. Group means and standard deviations are calculated leave-one-out for each respondent. Confirmatory group cells require effective N >= 100.

## Outcome and models
Primary outcome is C6120 at t+1, which is a household spending expectation, not realized spending. C6020 at t+12 is secondary if panel continuity and effective sample sizes permit.
M0: C6120_it + X_it + individual and wave fixed effects.
M1: M0 + C1120_it.
M2: M1 + U_it.
M3: M2 + leave-one-out group mean C1120 + leave-one-out D_g_t.
H1 tests the incremental contribution of U_it; H2 tests D_g_t conditional on group mean C1120, U_it and controls.

## Constraints
No individual-level microdata or respondent IDs may be exported. French results are primary. International replication is deferred until measurement comparability is verified.
