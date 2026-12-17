import sys
import unittest
from math import sin, cos, pi
from dataclasses import replace
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]))

from multivariate_engine import (
    BASE_FEATURES, evaluate_multivariate, generate_multivariate_panel,
    run_dgp_suite, _fit_multitask_group_lasso, _predict_multitask,
)


def _independent_group_coordinate_descent(x, y, lam, *, max_sweeps=20000, tol=1e-12):
    """Independent cyclic block-coordinate reference for tiny test problems."""
    n, p, q = len(x), len(x[0]), len(y[0])
    beta = [[0.0] * q for _ in range(p)]
    for _ in range(max_sweeps):
        largest_change = 0.0
        for j in range(p):
            residual_without_j = [
                [
                    y[i][k] - sum(
                        x[i][h] * beta[h][k] for h in range(p) if h != j
                    )
                    for k in range(q)
                ]
                for i in range(n)
            ]
            correlation = [
                sum(x[i][j] * residual_without_j[i][k] for i in range(n)) / n
                for k in range(q)
            ]
            norm = sum(value * value for value in correlation) ** 0.5
            curvature = sum(x[i][j] ** 2 for i in range(n)) / n
            shrink = max(0.0, 1.0 - lam / norm) if norm > 0 else 0.0
            updated = [shrink * value / curvature for value in correlation]
            largest_change = max(
                largest_change,
                max(abs(updated[k] - beta[j][k]) for k in range(q)),
            )
            beta[j] = updated
        if largest_change < tol:
            return beta
    raise AssertionError("independent coordinate-descent reference did not converge")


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

    def test_group_lasso_rejects_invalid_penalty_ratios(self):
        rows = generate_multivariate_panel(n=90, seed=620, scenario="null")
        features = BASE_FEATURES["M1_MACRO_PLUS_PSYCH_VECTOR"]
        targets = ("outcome_economic", "outcome_financial")
        for invalid in (-0.1, float("nan"), float("inf"), -float("inf"), "invalid"):
            with self.subTest(penalty_ratio=invalid):
                with self.assertRaises(ValueError):
                    _fit_multitask_group_lasso(rows[:60], features, targets, invalid)

    def test_group_lasso_lambda_max_boundary_and_constant_targets(self):
        rows = generate_multivariate_panel(n=90, seed=621, scenario="null")
        features = BASE_FEATURES["M1_MACRO_PLUS_PSYCH_VECTOR"]
        targets = ("outcome_economic", "outcome_financial")
        boundary = _fit_multitask_group_lasso(rows[:60], features, targets, 1.0)
        self.assertTrue(boundary[-2])
        self.assertLessEqual(boundary[-1], 1e-6)
        self.assertTrue(all(abs(value) < 1e-10 for group in boundary[4] for value in group))

        constant_rows = [
            replace(row, outcome_economic=7.0, outcome_financial=-3.0)
            for row in rows[:60]
        ]
        constant = _fit_multitask_group_lasso(constant_rows, features, targets, 0.3)
        self.assertTrue(constant[-2])
        self.assertLessEqual(constant[-1], 1e-6)
        self.assertTrue(all(abs(value) < 1e-10 for group in constant[4] for value in group))
        predictions = _predict_multitask(constant_rows[0], features, constant)
        self.assertEqual(predictions, [7.0, -3.0])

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


    def test_multigroup_solver_matches_independent_block_coordinate_descent(self):
        rows = generate_multivariate_panel(n=156, seed=2026, scenario="shared_signal")
        features = tuple(BASE_FEATURES["M1_MACRO_PLUS_PSYCH_VECTOR"][:3])
        targets = ("outcome_economic", "outcome_financial")
        # Orthogonal periodic design isolates optimizer agreement from
        # pathological collinearity while retaining a genuine multi-group case.
        rows = [
            replace(
                row,
                macro_growth=sin(2 * pi * i / 13),
                macro_inflation=cos(2 * pi * i / 13),
                macro_employment=sin(4 * pi * i / 13),
                outcome_economic=(
                    0.8 * sin(2 * pi * i / 13)
                    - 0.3 * cos(2 * pi * i / 13)
                    + 0.1 * sin(4 * pi * i / 13)
                    + 0.05 * sin(6 * pi * i / 13)
                ),
                outcome_financial=(
                    -0.2 * sin(2 * pi * i / 13)
                    + 0.7 * cos(2 * pi * i / 13)
                    + 0.4 * sin(4 * pi * i / 13)
                    + 0.05 * cos(6 * pi * i / 13)
                ),
            )
            for i, row in enumerate(rows)
        ]
        fitted = _fit_multitask_group_lasso(rows, features, targets, 0.2)
        self.assertTrue(fitted[-2], "proximal solver must converge")
        self.assertLessEqual(fitted[-1], 1e-6)

        n, p, q = len(rows), len(features), len(targets)
        xraw = [[float(getattr(row, feature)) for feature in features] for row in rows]
        yraw = [[float(getattr(row, target)) for target in targets] for row in rows]
        xmeans = [sum(row[j] for row in xraw) / n for j in range(p)]
        xscales = [
            (sum((row[j] - xmeans[j]) ** 2 for row in xraw) / n) ** 0.5
            for j in range(p)
        ]
        ymeans = [sum(row[k] for row in yraw) / n for k in range(q)]
        yscales = [
            (sum((row[k] - ymeans[k]) ** 2 for row in yraw) / n) ** 0.5
            for k in range(q)
        ]
        x = [[(row[j] - xmeans[j]) / xscales[j] for j in range(p)] for row in xraw]
        y = [[(row[k] - ymeans[k]) / yscales[k] for k in range(q)] for row in yraw]
        reference = _independent_group_coordinate_descent(x, y, fitted[5])
        proximal = fitted[4]

        def objective(beta):
            loss = sum(
                (y[i][k] - sum(x[i][j] * beta[j][k] for j in range(p))) ** 2
                for i in range(n) for k in range(q)
            ) / (2 * n)
            penalty = fitted[5] * sum(
                sum(value * value for value in beta[j]) ** 0.5 for j in range(p)
            )
            return loss + penalty

        self.assertLess(abs(objective(proximal) - objective(reference)), 1e-8)
        for j in range(p):
            for k in range(q):
                self.assertAlmostEqual(proximal[j][k], reference[j][k], delta=2e-4)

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



    def test_independent_ridge_adapter_matches_targetwise_reference(self):
        from multivariate_engine import (
            fit_independent_ridge, predict_independent_ridge,
            _fit_standardized, _predict,
        )
        rows = generate_multivariate_panel(n=100, seed=811, scenario="independent_dimensions")
        train, test = rows[:80], rows[80]
        features = BASE_FEATURES["M1_MACRO_PLUS_PSYCH_VECTOR"]
        targets = ("outcome_economic", "outcome_financial")
        fitted = fit_independent_ridge(train, features, targets, 0.7)
        predicted = predict_independent_ridge(test, features, fitted)
        self.assertEqual(set(fitted), set(targets))
        self.assertEqual(set(predicted), set(targets))
        for target in targets:
            reference = _fit_standardized(train, features, target, 0.7)
            self.assertEqual(fitted[target], reference)
            self.assertAlmostEqual(predicted[target], _predict(test, features, reference), places=12)

    def test_independent_ridge_adapter_rejects_invalid_inputs(self):
        from multivariate_engine import fit_independent_ridge, predict_independent_ridge
        rows = generate_multivariate_panel(n=90, seed=812, scenario="null")
        features = BASE_FEATURES["M0_MACRO"]
        with self.assertRaises(ValueError):
            fit_independent_ridge(rows[:60], features, (), 1.0)
        with self.assertRaises(ValueError):
            fit_independent_ridge(rows[:60], features, ("outcome_economic",), -1.0)
        with self.assertRaises(ValueError):
            predict_independent_ridge(rows[60], features, {})


    def test_repeated_kfold_partitions_are_deterministic_and_complete(self):
        from nested_cv import make_repeated_kfold_splits
        first = make_repeated_kfold_splits(53, n_splits=5, n_repeats=3, seed=91)
        second = make_repeated_kfold_splits(53, n_splits=5, n_repeats=3, seed=91)
        self.assertEqual(first, second)
        self.assertEqual(len(first), 15)
        for repeat in range(3):
            folds = [item for item in first if item["repeat"] == repeat]
            tests = [index for item in folds for index in item["test_indices"]]
            self.assertEqual(sorted(tests), list(range(53)))
            for item in folds:
                self.assertFalse(set(item["train_indices"]) & set(item["test_indices"]))

    def test_nested_cv_inner_folds_never_access_outer_test(self):
        from nested_cv import make_nested_cv_splits
        nested = make_nested_cv_splits(
            61, outer_splits=5, outer_repeats=2, inner_splits=4, seed=2026
        )
        self.assertEqual(len(nested), 10)
        for outer in nested:
            outer_train = set(outer["train_indices"])
            outer_test = set(outer["test_indices"])
            self.assertFalse(outer_train & outer_test)
            self.assertEqual(len(outer["inner_folds"]), 4)
            validation_seen = []
            for inner in outer["inner_folds"]:
                inner_train = set(inner["train_indices"])
                inner_valid = set(inner["validation_indices"])
                self.assertFalse(inner_train & inner_valid)
                self.assertTrue(inner_train <= outer_train)
                self.assertTrue(inner_valid <= outer_train)
                self.assertFalse(inner_train & outer_test)
                self.assertFalse(inner_valid & outer_test)
                validation_seen.extend(inner_valid)
            self.assertEqual(sorted(validation_seen), sorted(outer_train))

    def test_nested_cv_rejects_invalid_fold_configuration(self):
        from nested_cv import make_nested_cv_splits
        with self.assertRaises(ValueError):
            make_nested_cv_splits(20, outer_splits=1)
        with self.assertRaises(ValueError):
            make_nested_cv_splits(20, inner_splits=1)
        with self.assertRaises(ValueError):
            make_nested_cv_splits(20, outer_splits=5, inner_splits=20)

if __name__ == "__main__":
    unittest.main()
