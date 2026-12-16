import sys
import unittest
from dataclasses import replace
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]))

from multivariate_engine import (
    BASE_FEATURES, evaluate_multivariate, generate_multivariate_panel,
    run_dgp_suite, _fit_multitask_group_lasso, _predict_multitask,
)


class MultivariateEngineTests(unittest.TestCase):
    def test_declared_dgp_suite_and_reproducibility(self):
        a = generate_multivariate_panel(n=90, seed=77, scenario="shared_signal")
        b = generate_multivariate_panel(n=90, seed=77, scenario="shared_signal")
        self.assertEqual(a, b)
        self.assertEqual(len(BASE_FEATURES["M1_MACRO_PLUS_PSYCH_VECTOR"]), 10)
        self.assertIn("institutional_trust", BASE_FEATURES["M0_MACRO"])
        self.assertIn("belief_polarization", BASE_FEATURES["M2_JOINT_DISTRIBUTION"])

    def test_separates_predictor_and_outcome_dimensions(self):
        rows = generate_multivariate_panel(n=100, seed=4, scenario="independent_dimensions")
        one = evaluate_multivariate(rows, min_train=30, step=5, targets=("outcome_economic",))
        both = evaluate_multivariate(rows, min_train=30, step=5)
        self.assertEqual(one["outcome_dimension"], "one_or_multiple_outcomes_scored_separately")
        self.assertIn("outcome_economic", one["models"]["M1_MACRO_PLUS_PSYCH_VECTOR"])
        self.assertNotIn("outcome_financial", one["models"]["M1_MACRO_PLUS_PSYCH_VECTOR"])
        self.assertNotIn("normalized_joint_rmse", one["models"]["M1_MACRO_PLUS_PSYCH_VECTOR"])
        self.assertIn("outcome_financial", both["models"]["M1_MACRO_PLUS_PSYCH_VECTOR"])
        self.assertEqual(both["predictor_dimension"], "multivariate_vector_and_single_feature_ablations")

    def test_single_feature_ablation_and_macro_baseline_are_present(self):
        rows = generate_multivariate_panel(n=100, seed=5, scenario="suppressor")
        result = evaluate_multivariate(rows, min_train=30, step=5)
        self.assertIn("M0_MACRO", result["models"])
        self.assertIn("SINGLE_BELIEF_CONFIDENCE", result["models"])
        self.assertIn("M1_MACRO_PLUS_PSYCH_VECTOR", result["models"])
        self.assertIn("normalized_joint_rmse", result["models"]["M1_MACRO_PLUS_PSYCH_VECTOR"])

    def test_shared_selection_multitask_group_lasso_is_scored(self):
        rows = generate_multivariate_panel(n=100, seed=19, scenario="independent_dimensions")
        result = evaluate_multivariate(rows, min_train=30, step=10)
        model = result["models"]["M1_MULTI_TASK_GROUP_LASSO"]
        self.assertIn("outcome_economic", model)
        self.assertIn("outcome_financial", model)
        self.assertIn("normalized_joint_rmse", model)
        self.assertEqual(result["multi_task_model"],
                         "row_group_lasso_shared_feature_selection_across_outcomes")


    def test_ridge_target_models_are_separable_when_scored_jointly(self):
        rows = generate_multivariate_panel(n=100, seed=31, scenario="independent_dimensions")
        one = evaluate_multivariate(
            rows, min_train=30, step=10, targets=("outcome_economic",)
        )
        both = evaluate_multivariate(rows, min_train=30, step=10)
        for model in (
            "M0_MACRO", "M1_MACRO_PLUS_PSYCH_VECTOR",
            "M2_JOINT_DISTRIBUTION", "M3_DYNAMIC_INTERACTIONS",
            "SINGLE_BELIEF_CONFIDENCE", "SINGLE_BELIEF_UNCERTAINTY",
            "SINGLE_BELIEF_EXPECTATION",
        ):
            self.assertEqual(
                one["models"][model]["outcome_economic"],
                both["models"][model]["outcome_economic"],
            )



    def test_group_lasso_matches_one_group_closed_form_reference(self):
        rows = generate_multivariate_panel(n=100, seed=64, scenario="shared_signal")[:80]
        feature = BASE_FEATURES["M1_MACRO_PLUS_PSYCH_VECTOR"][0]
        targets = ("outcome_economic", "outcome_financial")
        fitted = _fit_multitask_group_lasso(rows, (feature,), targets, 0.3)

        x_raw = [float(getattr(row, feature)) for row in rows]
        x_mean = sum(x_raw) / len(x_raw)
        x_sd = (sum((value-x_mean)**2 for value in x_raw) / len(x_raw)) ** 0.5
        z = [(value-x_mean)/x_sd for value in x_raw]
        correlations = []
        for target in targets:
            y_raw = [float(getattr(row, target)) for row in rows]
            y_mean = sum(y_raw) / len(y_raw)
            y_sd = (sum((value-y_mean)**2 for value in y_raw) / len(y_raw)) ** 0.5
            y_z = [(value-y_mean)/y_sd for value in y_raw]
            correlations.append(sum(a*b for a, b in zip(z, y_z))/len(rows))
        correlation_norm = sum(value*value for value in correlations) ** 0.5
        expected = [(1.0-0.3)*value for value in correlations]
        self.assertTrue(fitted[-2], "solver must satisfy its convergence checks")
        self.assertLessEqual(fitted[-1], 1e-6)
        for actual, reference in zip(fitted[4][0], expected):
            self.assertAlmostEqual(actual, reference, places=6)
        self.assertAlmostEqual(fitted[5], 0.3*correlation_norm, places=10)

    def test_group_lasso_kkt_residual_checks_active_and_zero_groups(self):
        from multivariate_engine import _group_lasso_kkt_residual
        x = [[1.0, 0.0], [0.0, 1.0]]
        beta = [[1.0, 0.0], [0.0, 0.0]]
        lam = 0.5
        y = [
            [beta[0][0] + 2.0 * lam, beta[0][1]],
            [beta[1][0], beta[1][1]],
        ]
        self.assertLess(_group_lasso_kkt_residual(x, y, beta, lam), 1e-12)
        bad_beta = [[0.0, 0.0], [0.0, 0.0]]
        self.assertGreater(_group_lasso_kkt_residual(x, y, bad_beta, lam), 0.1)
        # A nonzero but tiny active group must use the active KKT
        # equation; classifying it as a zero group can hide wrong direction.
        tiny_beta = [[1e-14, 0.0], [0.0, 0.0]]
        tiny_y = [[1e-14, 0.0], [0.0, 1.0]]
        self.assertGreater(
            _group_lasso_kkt_residual(x, tiny_y, tiny_beta, lam), 0.5
        )

    def test_group_lasso_kkt_normalization_detects_tiny_signal_violation(self):
        from multivariate_engine import _group_lasso_kkt_residual
        x = [[1.0], [-1.0]]
        y = [[1e-10], [-1e-10]]
        beta = [[0.0]]
        # lambda is deliberately too small relative to the gradient. The
        # normalized residual must remain order-one rather than being hidden
        # by an absolute scale floor of 1.
        residual = _group_lasso_kkt_residual(x, y, beta, 0.1e-10)
        self.assertGreater(residual, 0.8)

    def test_group_lasso_kkt_normalization_detects_sub_floor_violation(self):
        from multivariate_engine import _group_lasso_kkt_residual
        x = [[1.0], [-1.0]]
        y = [[1e-20], [-1e-20]]
        beta = [[0.0]]
        residual = _group_lasso_kkt_residual(x, y, beta, 0.1e-20)
        self.assertGreater(residual, 0.8)

    def test_group_lasso_reports_nonconvergence_below_floating_precision(self):
        rows = generate_multivariate_panel(n=100, seed=68, scenario="shared_signal")
        feature = BASE_FEATURES["M1_MACRO_PLUS_PSYCH_VECTOR"][0]
        orthogonalizer = BASE_FEATURES["M1_MACRO_PLUS_PSYCH_VECTOR"][1]
        x = [float(getattr(row, feature)) for row in rows]
        z = [float(getattr(row, orthogonalizer)) for row in rows]
        x_mean = sum(x) / len(x)
        z_mean = sum(z) / len(z)
        xc = [value - x_mean for value in x]
        zc = [value - z_mean for value in z]
        projection = sum(a*b for a, b in zip(xc, zc)) / sum(a*a for a in xc)
        orthogonal = [zc[i] - projection*xc[i] for i in range(len(rows))]
        epsilon = 1e-13
        engineered = [
            replace(
                row,
                outcome_economic=orthogonal[i] + epsilon*xc[i],
                outcome_financial=-0.7*orthogonal[i] + epsilon*xc[i],
            )
            for i, row in enumerate(rows)
        ]
        fitted = _fit_multitask_group_lasso(
            engineered, (feature,),
            ("outcome_economic", "outcome_financial"), 0.3
        )
        self.assertGreater(fitted[5], 0.0)
        self.assertLess(fitted[5] / 0.3, 1e-12)
        # The solver must attempt the fit, then reject it if finite-precision
        # arithmetic prevents the relative KKT tolerance from being met.
        self.assertGreater(fitted[-3], 0, "tiny nonzero signal must not take the exact-zero shortcut")
        self.assertFalse(fitted[-2], "unresolved tiny signal must be marked non-converged")
        self.assertGreater(fitted[-1], 1e-6)

    def test_group_lasso_matches_independent_multigroup_coordinate_descent(self):
        rows = generate_multivariate_panel(n=110, seed=69, scenario="shared_signal")
        features = (
            "macro_growth", "macro_inflation", "macro_employment",
            "institutional_trust",
        )
        targets = ("outcome_economic", "outcome_financial")
        fitted = _fit_multitask_group_lasso(rows, features, targets, 0.3)
        self.assertTrue(fitted[-2])
        self.assertLessEqual(fitted[-1], 1e-6)

        xmean, xscale, ymean, yscale, beta, lam = fitted[:6]
        n, p, q = len(rows), len(features), len(targets)
        x = [
            [(float(getattr(row, feature))-xmean[j])/xscale[j]
             for j, feature in enumerate(features)]
            for row in rows
        ]
        y = [
            [(float(getattr(row, target))-ymean[k])/yscale[k]
             for k, target in enumerate(targets)]
            for row in rows
        ]

        # Independent cyclic block-coordinate minimization. Each block has
        # a closed-form group soft-threshold update conditional on other
        # blocks; residuals are maintained incrementally.
        reference = [[0.0]*q for _ in range(p)]
        residual = [list(row) for row in y]  # Y - X B, initially B = 0
        for _ in range(50000):
            largest_change = 0.0
            for j in range(p):
                column_norm = sum(x[i][j]**2 for i in range(n))/n
                partial = [
                    [residual[i][k] + x[i][j]*reference[j][k]
                     for k in range(q)]
                    for i in range(n)
                ]
                correlation = [
                    sum(x[i][j]*partial[i][k] for i in range(n))/n
                    for k in range(q)
                ]
                norm = sum(value*value for value in correlation)**0.5
                if column_norm <= 1e-15 or norm <= lam:
                    updated = [0.0]*q
                else:
                    shrink = 1.0 - lam/(column_norm*norm)
                    updated = [shrink*value/column_norm for value in correlation]
                largest_change = max(
                    largest_change,
                    sum((updated[k]-reference[j][k])**2 for k in range(q))**0.5,
                )
                for i in range(n):
                    for k in range(q):
                        residual[i][k] = partial[i][k] - x[i][j]*updated[k]
                reference[j] = updated
            if largest_change < 1e-12:
                break
        else:
            self.fail("independent coordinate-descent reference did not converge")

        def objective(coefficients):
            loss = 0.0
            for i in range(n):
                for k in range(q):
                    error = sum(x[i][j]*coefficients[j][k] for j in range(p))-y[i][k]
                    loss += error*error
            penalty = sum(
                sum(coefficients[j][k]**2 for k in range(q))**0.5
                for j in range(p)
            )
            return loss/(2*n) + lam*penalty

        solver_objective = objective(beta)
        reference_objective = objective(reference)
        self.assertLessEqual(abs(solver_objective-reference_objective), 1e-9)

        # Independently verify the reference's active/zero-group KKT rules.
        ref_residual = [
            [sum(x[i][j]*reference[j][k] for j in range(p))-y[i][k]
             for k in range(q)]
            for i in range(n)
        ]
        gradients = [
            [sum(x[i][j]*ref_residual[i][k] for i in range(n))/n
             for k in range(q)]
            for j in range(p)
        ]
        violations = []
        gradient_norms = []
        for j in range(p):
            bnorm = sum(value*value for value in reference[j])**0.5
            gnorm = sum(value*value for value in gradients[j])**0.5
            gradient_norms.append(gnorm)
            if bnorm > 0.0:
                violations.append(sum(
                    (gradients[j][k]+lam*reference[j][k]/bnorm)**2
                    for k in range(q)
                )**0.5)
            else:
                violations.append(max(0.0, gnorm-lam))
        scale = max([1e-300, lam] + gradient_norms)
        self.assertLessEqual(max(violations)/scale, 1e-7)

    def test_group_lasso_reports_convergence_and_zero_signal_solution(self):
        rows = generate_multivariate_panel(n=120, seed=62, scenario="null")
        features = BASE_FEATURES["M1_MACRO_PLUS_PSYCH_VECTOR"]
        fitted = _fit_multitask_group_lasso(
            rows[:90], features, ("outcome_economic", "outcome_financial"), 1.0
        )
        self.assertTrue(fitted[-2], "solver must report convergence")
        self.assertLessEqual(fitted[-3], 2000)
        self.assertLessEqual(fitted[-1], 1e-6)
        predictions = _predict_multitask(rows[90], features, fitted)
        self.assertEqual(len(predictions), 2)
        self.assertTrue(all(abs(value) < 1e-8 for row in fitted[4] for value in row))

    def test_group_lasso_handles_collinear_features_and_p_greater_than_n(self):
        rows = generate_multivariate_panel(n=90, seed=63, scenario="shared_signal")
        features = tuple(BASE_FEATURES["M1_MACRO_PLUS_PSYCH_VECTOR"]) + tuple(
            BASE_FEATURES["M1_MACRO_PLUS_PSYCH_VECTOR"]
        )
        fitted = _fit_multitask_group_lasso(
            rows[:13], features, ("outcome_economic", "outcome_financial"), 0.3
        )
        self.assertTrue(fitted[-2], "solver must report convergence under collinearity and p>n")
        self.assertLessEqual(fitted[-3], 2000)
        self.assertLessEqual(fitted[-1], 1e-6)
        self.assertTrue(all(isinstance(value, float) for row in fitted[4] for value in row))

    def test_deterministic_suite_contract(self):
        result = run_dgp_suite(n=90, seeds=1, min_train=30, step=10)
        self.assertEqual(result["n_scenarios"], 10)
        self.assertEqual(result["n_cells"], 10)
        self.assertEqual(result["status"], "synthetic_software_stress_test")

    def test_rejects_unsorted_duplicate_and_nonfinite_panel_values(self):
        rows = generate_multivariate_panel(n=90, scenario="null")
        with self.assertRaises(ValueError):
            evaluate_multivariate([rows[1], rows[0]] + rows[2:], min_train=30)
        duplicated = [rows[0], replace(rows[1], time=rows[0].time)] + rows[2:]
        with self.assertRaises(ValueError):
            evaluate_multivariate(duplicated, min_train=30)
        invalid = [replace(rows[0], belief_uncertainty=float("nan"))] + rows[1:]
        with self.assertRaises(ValueError):
            evaluate_multivariate(invalid, min_train=30)


    def test_rejects_unverifiable_or_misaligned_lag_provenance(self):
        rows = generate_multivariate_panel(n=90, seed=51, scenario="cross_lag")
        missing_source = [
            replace(row, lag_source_time=None) if i == 12 else row
            for i, row in enumerate(rows)
        ]
        with self.assertRaises(ValueError):
            evaluate_multivariate(missing_source, min_train=30, step=10)
        wrong_source = [
            replace(row, lag_source_time=rows[i-2].time) if i == 12 else row
            for i, row in enumerate(rows)
        ]
        with self.assertRaises(ValueError):
            evaluate_multivariate(wrong_source, min_train=30, step=10)
        wrong_value = [
            replace(row, lag_confidence=row.lag_confidence + 0.25) if i == 12 else row
            for i, row in enumerate(rows)
        ]
        with self.assertRaises(ValueError):
            evaluate_multivariate(wrong_value, min_train=30, step=10)

    def test_rejects_invalid_panel_and_target(self):
        with self.assertRaises(ValueError):
            generate_multivariate_panel(n=20, scenario="null")
        rows = generate_multivariate_panel(n=90, scenario="null")
        with self.assertRaises(ValueError):
            evaluate_multivariate(rows, min_train=30, targets=("invented_target",))


if __name__ == "__main__":
    unittest.main()
