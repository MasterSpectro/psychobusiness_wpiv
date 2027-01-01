"""PPM V2 multivariate forecasting core.

Standard-library-only research prototype. It separates:
(1) multivariate predictors -> one or several outcomes;
(2) one predictor block -> multivariate outcomes.
All preprocessing and ridge selection are fitted inside each chronological
training window. Synthetic DGP recovery is a software/mechanism test only.
"""
from dataclasses import dataclass
from math import sqrt, isfinite
from random import Random

TARGETS = ("outcome_economic", "outcome_financial")
MACRO = ("macro_growth", "macro_inflation", "macro_employment")
PSYCH = ("belief_confidence", "belief_uncertainty", "belief_expectation")
STRUCTURAL = ("institutional_trust", "institutional_stability",
              "demographic_education", "household_resources")
DISTRIBUTION = ("belief_dispersion", "belief_skewness", "belief_polarization")
BASELINE = MACRO + STRUCTURAL
JOINT_FEATURES = PSYCH + DISTRIBUTION + (
    "psych_confidence_sq", "psych_uncertainty_sq",
    "psych_expectation_sq", "psych_confidence_uncertainty",
    "psych_confidence_expectation", "psych_uncertainty_expectation",
    "belief_polarization_sq",
)
BASE_FEATURES = {
    "M0_MACRO": BASELINE,
    "M1_MACRO_PLUS_PSYCH_VECTOR": BASELINE + PSYCH,
    "M2_JOINT_DISTRIBUTION": BASELINE + JOINT_FEATURES,
    "M3_DYNAMIC_INTERACTIONS": BASELINE + JOINT_FEATURES + (
        "lag_confidence", "lag_uncertainty", "lag_expectation",
        "macro_growth_x_confidence", "macro_inflation_x_uncertainty",
        "macro_employment_x_expectation",
    ),
    "PSYCH_ONLY": PSYCH + DISTRIBUTION,
}
RIDGE_GRID = (0.01, 0.1, 1.0, 10.0, 100.0)


@dataclass(frozen=True)
class PanelRow:
    time: int
    macro_growth: float
    macro_inflation: float
    macro_employment: float
    institutional_trust: float
    institutional_stability: float
    demographic_education: float
    household_resources: float
    belief_confidence: float
    belief_uncertainty: float
    belief_expectation: float
    belief_dispersion: float
    belief_skewness: float
    belief_polarization: float
    lag_confidence: float
    lag_uncertainty: float
    lag_expectation: float
    psych_confidence_sq: float
    psych_uncertainty_sq: float
    psych_expectation_sq: float
    psych_confidence_uncertainty: float
    psych_confidence_expectation: float
    psych_uncertainty_expectation: float
    belief_polarization_sq: float
    macro_growth_x_confidence: float
    macro_inflation_x_uncertainty: float
    macro_employment_x_expectation: float
    outcome_economic: float
    outcome_financial: float


def _features(row, names):
    return [float(getattr(row, name)) for name in names]


def _solve(matrix, vector):
    a = [list(map(float, r)) + [float(vector[i])] for i, r in enumerate(matrix)]
    n = len(a)
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(a[r][col]))
        if abs(a[pivot][col]) < 1e-12:
            raise ValueError("singular ridge system")
        a[col], a[pivot] = a[pivot], a[col]
        scale = a[col][col]
        a[col] = [v / scale for v in a[col]]
        for r in range(n):
            if r != col:
                factor = a[r][col]
                a[r] = [a[r][c] - factor * a[col][c] for c in range(n + 1)]
    return [a[i][-1] for i in range(n)]


def _fit_standardized(rows, features, target, penalty):
    if len(rows) < 8:
        raise ValueError("at least eight training rows are required")
    x_raw = [_features(r, features) for r in rows]
    y_raw = [float(getattr(r, target)) for r in rows]
    means = [sum(row[j] for row in x_raw) / len(rows) for j in range(len(features))]
    scales = []
    for j, mean in enumerate(means):
        variance = sum((row[j] - mean) ** 2 for row in x_raw) / len(rows)
        scales.append(sqrt(variance) if variance > 1e-16 else 1.0)
    y_mean = sum(y_raw) / len(rows)
    y_scale = sqrt(sum((y-y_mean)**2 for y in y_raw) / len(rows))
    if y_scale < 1e-12:
        y_scale = 1.0
    z = [[(row[j]-means[j])/scales[j] for j in range(len(features))] for row in x_raw]
    p = len(features) + 1
    xtx = [[0.0]*p for _ in range(p)]
    xty = [0.0]*p
    for values, y in zip(z, y_raw):
        vector = [1.0] + values
        ys = (y-y_mean)/y_scale
        for i in range(p):
            xty[i] += vector[i]*ys
            for j in range(p):
                xtx[i][j] += vector[i]*vector[j]
    for i in range(1, p):
        xtx[i][i] += penalty
    beta = _solve(xtx, xty)
    return (means, scales, y_mean, y_scale, beta)


def _predict(row, features, fitted):
    means, scales, y_mean, y_scale, beta = fitted
    z = _features(row, features)
    standardized = beta[0] + sum(
        beta[j+1] * ((z[j]-means[j])/scales[j])
        for j in range(len(features))
    )
    return y_mean + y_scale * standardized


def _choose_penalty(rows, features, target, min_inner=12):
    """Chronological inner validation; all scaling is refitted per inner fold."""
    if len(rows) < min_inner + 8:
        return 1.0
    cut = max(min_inner, int(len(rows)*0.75))
    train, valid = rows[:cut], rows[cut:]
    if len(valid) < 3:
        return 1.0
    best = None
    for penalty in RIDGE_GRID:
        try:
            fitted = _fit_standardized(train, features, target, penalty)
            errors = [float(getattr(r, target))-_predict(r, features, fitted) for r in valid]
            loss = sum(e*e for e in errors)/len(errors)
        except (ValueError, ZeroDivisionError):
            continue
        if best is None or loss < best[0]:
            best = (loss, penalty)
    return best[1] if best else 1.0


MULTITASK_RATIO_GRID = (0.01, 0.03, 0.1, 0.3, 1.0)


def _fit_multitask_group_lasso(rows, features, targets, penalty_ratio):
    """Row-sparse multi-task regression via proximal gradient.

    Minimize (1/(2n))*||Y-XB||_F^2 + lambda*sum_j ||B[j,:]||_2
    after train-only centering/scaling. The group penalty selects predictors
    jointly across outcomes; it does not model residual covariance.
    """
    n, p, q = len(rows), len(features), len(targets)
    if n < 12 or p == 0 or q == 0:
        raise ValueError("insufficient rows/features/targets for multi-task model")
    xraw = [_features(r, features) for r in rows]
    yraw = [[float(getattr(r, t)) for t in targets] for r in rows]
    xmean = [sum(x[j] for x in xraw)/n for j in range(p)]
    xscale = []
    for j in range(p):
        v = sum((x[j]-xmean[j])**2 for x in xraw)/n
        xscale.append(sqrt(v) if v > 1e-16 else 1.0)
    ymean = [sum(y[k] for y in yraw)/n for k in range(q)]
    yscale = []
    for k in range(q):
        v = sum((y[k]-ymean[k])**2 for y in yraw)/n
        yscale.append(sqrt(v) if v > 1e-16 else 1.0)
    x = [[(row[j]-xmean[j])/xscale[j] for j in range(p)] for row in xraw]
    y = [[(row[k]-ymean[k])/yscale[k] for k in range(q)] for row in yraw]
    correlations = [[sum(x[i][j]*y[i][k] for i in range(n))/n
                     for k in range(q)] for j in range(p)]
    lambda_max = max(sqrt(sum(v*v for v in row)) for row in correlations)
    lam = penalty_ratio*lambda_max
    if lambda_max < 1e-12:
        return xmean, xscale, ymean, yscale, [[0.0]*q for _ in range(p)], lam, 0

    # Power iteration estimates the Lipschitz constant ||X'X/n||_2.
    v = [1.0/sqrt(p)]*p
    for _ in range(80):
        xv = [sum(xi[j]*v[j] for j in range(p)) for xi in x]
        nxt = [sum(x[i][j]*xv[i] for i in range(n))/n for j in range(p)]
        norm = sqrt(sum(z*z for z in nxt))
        if norm < 1e-14:
            break
        v = [z/norm for z in nxt]
    xv = [sum(xi[j]*v[j] for j in range(p)) for xi in x]
    lipschitz = sum(z*z for z in xv)/n
    step = 1.0/max(lipschitz, 1e-12)
    beta = [[0.0]*q for _ in range(p)]
    accelerated = [[0.0]*q for _ in range(p)]
    momentum = 1.0
    iterations = 0
    for iteration in range(1, 301):
        residual = [[sum(x[i][j]*accelerated[j][k] for j in range(p))-y[i][k]
                     for k in range(q)] for i in range(n)]
        grad = [[sum(x[i][j]*residual[i][k] for i in range(n))/n
                 for k in range(q)] for j in range(p)]
        z = [[accelerated[j][k]-step*grad[j][k] for k in range(q)]
             for j in range(p)]
        updated = []
        for j in range(p):
            norm = sqrt(sum(value*value for value in z[j]))
            shrink = max(0.0, 1.0-step*lam/norm) if norm > 0 else 0.0
            updated.append([value*shrink for value in z[j]])
        delta = sqrt(sum((updated[j][k]-beta[j][k])**2
                         for j in range(p) for k in range(q)))
        scale = 1.0+sqrt(sum(beta[j][k]**2 for j in range(p) for k in range(q)))
        next_momentum = (1.0+sqrt(1.0+4.0*momentum*momentum))/2.0
        factor = (momentum-1.0)/next_momentum
        accelerated = [[updated[j][k]+factor*(updated[j][k]-beta[j][k])
                        for k in range(q)] for j in range(p)]
        beta, momentum = updated, next_momentum
        iterations = iteration
        if delta/scale < 1e-6:
            break
    return xmean, xscale, ymean, yscale, beta, lam, iterations


def _predict_multitask(row, features, fitted):
    xmean, xscale, ymean, yscale, beta, _, _ = fitted
    z = [(float(getattr(row, f))-xmean[j])/xscale[j]
         for j, f in enumerate(features)]
    q = len(ymean)
    return [ymean[k]+yscale[k]*sum(z[j]*beta[j][k] for j in range(len(features)))
            for k in range(q)]


def _choose_multitask_penalty(rows, features, targets):
    if len(rows) < 24:
        return 0.1
    cut = max(12, int(len(rows)*0.75))
    train, valid = rows[:cut], rows[cut:]
    if len(valid) < 3:
        return 0.1
    best = None
    for ratio in MULTITASK_RATIO_GRID:
        try:
            fitted = _fit_multitask_group_lasso(train, features, targets, ratio)
            predictions = [_predict_multitask(row, features, fitted) for row in valid]
            loss = 0.0
            for k, target in enumerate(targets):
                errors = [float(row.__getattribute__(target))-pred[k]
                          for row, pred in zip(valid, predictions)]
                rmse = sqrt(sum(e*e for e in errors)/len(errors))
                loss += rmse/(fitted[3][k] or 1.0)
            loss /= len(targets)
        except (ValueError, ZeroDivisionError):
            continue
        if best is None or loss < best[0]:
            best = (loss, ratio)
    return best[1] if best else 0.1


def _metrics(actual, predicted):
    errors = [a-p for a, p in zip(actual, predicted)]
    return {"n": len(errors),
            "mae": sum(abs(e) for e in errors)/len(errors),
            "rmse": sqrt(sum(e*e for e in errors)/len(errors))}


def _linear_drift_forecast(train_rows, target, forecast_time):
    """Extrapolate the OLS linear trend in the target using training rows only."""
    times = [float(row.time) for row in train_rows]
    values = [float(getattr(row, target)) for row in train_rows]
    mean_time = sum(times) / len(times)
    mean_value = sum(values) / len(values)
    denominator = sum((time - mean_time) ** 2 for time in times)
    slope = (sum((time - mean_time) * (value - mean_value)
                for time, value in zip(times, values)) / denominator
             if denominator > 0 else 0.0)
    return values[-1] + slope * (float(forecast_time) - times[-1])


def _aggregate(target_metrics, train_rows):
    # Predeclared equal-weight average of target-specific RMSE normalized by
    # each target's training SD; avoids post-hoc unit/weight selection.
    normalized = []
    for target in TARGETS:
        vals = [float(getattr(r, target)) for r in train_rows]
        mean = sum(vals)/len(vals)
        sd = sqrt(sum((v-mean)**2 for v in vals)/len(vals)) or 1.0
        normalized.append(target_metrics[target]["rmse"]/sd)
    return sum(normalized)/len(normalized)


def _validate_panel(rows, targets):
    if not rows:
        raise ValueError("panel must not be empty")
    previous_time = None
    required = set(name for block in BASE_FEATURES.values() for name in block) | set(TARGETS)
    for row in rows:
        raw_time = getattr(row, "time", None)
        if raw_time is None or not isfinite(float(raw_time)):
            raise ValueError("every row requires a finite timestamp")
        current_time = float(raw_time)
        if previous_time is not None and current_time <= previous_time:
            raise ValueError("rows must be strictly ordered by unique increasing timestamps")
        previous_time = current_time
        for name in required:
            value = float(getattr(row, name))
            if not isfinite(value):
                raise ValueError(f"non-finite or missing value in required field: {name}")


def _audit_feature_availability(rows, availability_by_feature, *, min_train, step):
    """Verify each forecast-row predictor was available by the prior origin time.

    availability_by_feature maps each predictor name to a sequence aligned with
    rows. Values are numeric timestamps in the same time scale as PanelRow.time.
    """
    required = sorted(set(name for block in BASE_FEATURES.values() for name in block))
    missing = [name for name in required if name not in availability_by_feature]
    if missing:
        raise ValueError("availability timestamps missing for predictors: " + ", ".join(missing))
    bad = []
    checked = 0
    for index in range(min_train, len(rows), step):
        origin_time = float(rows[index-1].time)
        for feature in required:
            timestamps = availability_by_feature[feature]
            if len(timestamps) != len(rows):
                raise ValueError(f"availability sequence length mismatch for {feature}")
            raw = timestamps[index]
            if raw is None:
                bad.append({"row_index": index, "feature": feature, "reason": "missing_availability"})
                continue
            try:
                available_at = float(raw)
            except (TypeError, ValueError):
                bad.append({"row_index": index, "feature": feature, "reason": "invalid_availability"})
                continue
            if not isfinite(available_at):
                bad.append({"row_index": index, "feature": feature, "reason": "nonfinite_availability"})
                continue
            checked += 1
            if available_at > origin_time:
                bad.append({"row_index": index, "feature": feature,
                            "available_at": available_at, "origin_time": origin_time,
                            "reason": "available_after_forecast_origin"})
    return {"status": "passed" if not bad else "failed",
            "rule": "predictor availability timestamp must be <= previous training row timestamp",
            "n_forecast_origins": len(range(min_train, len(rows), step)),
            "n_predictor_origin_checks": checked,
            "n_violations": len(bad), "violations": bad[:100],
            "truncated_violations": len(bad) > 100}


def evaluate_multivariate(rows, *, min_train=50, step=1, targets=TARGETS, availability_by_feature=None):
    if len(rows) <= min_train or min_train < 20 or step < 1:
        raise ValueError("need > min_train rows; min_train >= 20 and step >= 1")
    _validate_panel(rows, targets)
    availability_audit = (_audit_feature_availability(rows, availability_by_feature, min_train=min_train, step=step) if availability_by_feature is not None else {"status": "unverified", "reason": "feature availability timestamps were not supplied; results are conditional on predictors from the scored row"})
    if availability_audit["status"] == "failed":
        raise ValueError("temporal availability audit failed: " + str(availability_audit["n_violations"]) + " predictor values were unavailable at forecast origin")
    if tuple(targets) not in (("outcome_economic",), ("outcome_financial",), TARGETS):
        raise ValueError("targets must be one supported outcome or both outcomes")
    models = list(BASE_FEATURES) + ["M1_MULTI_TASK_GROUP_LASSO"]
    # Single-variable psychological ablations guard against false claims that
    # a joint vector beats a simple, stronger single indicator.
    for feature in PSYCH:
        models.append("SINGLE_" + feature.upper())
    records = {name: {target: {"actual": [], "predicted": []} for target in targets}
               for name in models}
    persistence = {target: {"actual": [], "predicted": []} for target in targets}
    expanding_mean = {target: {"actual": [], "predicted": []} for target in targets}
    drift = {target: {"actual": [], "predicted": []} for target in targets}
    forecast_records = []
    origins = []
    for origin in range(min_train, len(rows), step):
        train, test = rows[:origin], rows[origin]
        origins.append(test.time)
        forecast_origin = str(rows[origin-1].time)
        valid_time = str(test.time)
        for target in targets:
            actual_value = float(getattr(test, target))
            train_values = [float(getattr(row, target)) for row in train]
            persistence[target]["actual"].append(actual_value)
            persistence[target]["predicted"].append(train_values[-1])
            expanding_mean[target]["actual"].append(actual_value)
            expanding_mean[target]["predicted"].append(sum(train_values) / len(train_values))
            drift[target]["actual"].append(actual_value)
            drift_forecast = _linear_drift_forecast(train, target, test.time)
            drift[target]["predicted"].append(drift_forecast)
            for model_id, prediction in (
                ("NAIVE_PERSISTENCE", train_values[-1]),
                ("NAIVE_EXPANDING_MEAN", sum(train_values) / len(train_values)),
                ("NAIVE_DRIFT_LINEAR_TREND", drift_forecast),
            ):
                forecast_records.append({
                    "model_id": model_id, "target_id": target,
                    "origin": forecast_origin, "valid_time": valid_time,
                    "horizon": 1, "actual": actual_value, "predicted": prediction,
                })
        for model in models:
            if model == "M1_MULTI_TASK_GROUP_LASSO":
                features = BASE_FEATURES["M1_MACRO_PLUS_PSYCH_VECTOR"]
                penalty_ratio = _choose_multitask_penalty(train, features, targets)
                fitted = _fit_multitask_group_lasso(train, features, targets, penalty_ratio)
                forecasts = _predict_multitask(test, features, fitted)
                for k, target in enumerate(targets):
                    actual_value = float(getattr(test, target))
                    records[model][target]["actual"].append(actual_value)
                    records[model][target]["predicted"].append(forecasts[k])
                    forecast_records.append({
                        "model_id": model, "target_id": target,
                        "origin": forecast_origin, "valid_time": valid_time,
                        "horizon": 1, "actual": actual_value, "predicted": forecasts[k],
                    })
                continue
            if model.startswith("SINGLE_"):
                feature = next(f for f in PSYCH if model == "SINGLE_"+f.upper())
                features = (feature,)
            else:
                features = BASE_FEATURES[model]
            for target in targets:
                penalty = _choose_penalty(train, features, target)
                fitted = _fit_standardized(train, features, target, penalty)
                forecast = _predict(test, features, fitted)
                actual_value = float(getattr(test, target))
                records[model][target]["actual"].append(actual_value)
                records[model][target]["predicted"].append(forecast)
                forecast_records.append({
                    "model_id": model, "target_id": target,
                    "origin": forecast_origin, "valid_time": valid_time,
                    "horizon": 1, "actual": actual_value, "predicted": forecast,
                })
    output = {}
    for target in targets:
        output["NAIVE_PERSISTENCE"] = output.get("NAIVE_PERSISTENCE", {})
        output["NAIVE_PERSISTENCE"][target] = _metrics(
            persistence[target]["actual"], persistence[target]["predicted"])
    output["NAIVE_EXPANDING_MEAN"] = {target: _metrics(expanding_mean[target]["actual"], expanding_mean[target]["predicted"]) for target in targets}
    output["NAIVE_DRIFT_LINEAR_TREND"] = {target: _metrics(drift[target]["actual"], drift[target]["predicted"]) for target in targets}
    for model, by_target in records.items():
        output[model] = {}
        for target in targets:
            actual, predicted = by_target[target]["actual"], by_target[target]["predicted"]
            if len(actual) != len(origins) or len(predicted) != len(origins):
                raise RuntimeError("models must be scored on identical forecast origins")
            output[model][target] = _metrics(actual, predicted)
        if len(targets) > 1 and all(output[model][t].get("n", 0) for t in targets):
            output[model]["normalized_joint_rmse"] = _aggregate(
                {t: output[model][t] for t in targets}, rows[:min_train])
    return {
        "status": "completed_synthetic_or_user_supplied_panel",
        "evaluation": ("expanding_window_with_predictor_availability_verified_at_origin" if availability_by_feature is not None else "expanding_window_conditional_on_scored_row_predictors"),
        "prediction_interpretation": ("forecast_eligible_on_temporally_audited_inputs" if availability_by_feature is not None else "contemporaneous_conditional_estimation_not_an_operational_forecast"),
        "forecast_readiness": availability_audit["status"],
        "availability_audit": availability_audit,
        "predictor_dimension": "multivariate_vector_and_single_feature_ablations",
        "multi_task_model": "row_group_lasso_shared_feature_selection_across_outcomes",
        "outcome_dimension": "one_or_multiple_outcomes_scored_separately",
        "min_train": min_train, "step": step, "origins": origins,
        "models": output,
        "forecast_records": forecast_records,
        "selection_rule": "ridge penalties selected per target within each training window; multi-task group-lasso ratio selected on joint normalized loss in chronological inner validation; all naive baselines use only the current expanding training window",
        "naive_baselines": ["NAIVE_PERSISTENCE: last observed target", "NAIVE_EXPANDING_MEAN: mean of observed training target", "NAIVE_DRIFT_LINEAR_TREND: training-only linear trend extrapolated to the next timestamp"],
        "joint_loss": "equal-weight mean of target RMSE divided by target SD estimated on initial training block",
        "limitations": [
            "no survey weights, strata, PSUs or replicate weights are inferred",
            "no missing-data imputation is performed",
            "the supplied rows must already be ordered and timestamp-audited",
            "the normalized joint score is descriptive and does not replace target-specific scores",
            "synthetic DGP recovery is not empirical validation or causal identification",
        ],
    }


def generate_multivariate_panel(n=240, seed=20261216, scenario="shared_signal"):
    """Generate auditable multivariate DGPs with distinct psychological mechanisms."""
    allowed = {"null", "shared_signal", "independent_dimensions", "suppressor",
               "interaction", "nonlinear", "cross_lag", "heterogeneous",
               "correlated_noise", "polarization_proxy"}
    if n < 80 or scenario not in allowed:
        raise ValueError("n >= 80 and a declared scenario are required")
    rng = Random(seed)
    rows, previous = [], [0.0, 0.0, 0.0]
    y1 = y2 = 0.0
    for t in range(n):
        macro = [rng.gauss(0, 1) for _ in range(3)]
        institutional_trust = rng.gauss(0, 1)
        institutional_stability = 0.4*institutional_trust + rng.gauss(0, 0.8)
        demographic_education = rng.gauss(0, 1)
        household_resources = 0.3*demographic_education + rng.gauss(0, 1)
        belief_dispersion = max(0.05, 0.8 + 0.25*abs(rng.gauss(0, 1)))
        belief_skewness = rng.gauss(0, 0.35)
        belief_polarization = abs(rng.gauss(0, 1))
        latent = rng.gauss(0, 1)
        p1 = 0.65*latent + rng.gauss(0, 0.65)
        p2 = -0.25*latent + rng.gauss(0, 0.75)
        p3 = 0.30*latent + rng.gauss(0, 0.70)
        if scenario == "polarization_proxy":
            p2 = abs(rng.gauss(0.8, 0.7)) * (1 if rng.random() > 0.5 else -1)
        effect1 = effect2 = 0.0
        if scenario == "shared_signal":
            effect1, effect2 = 0.55*latent, -0.35*latent
        elif scenario == "independent_dimensions":
            effect1, effect2 = 0.5*p1 + 0.4*p2, -0.45*p2 + 0.4*p3
        elif scenario == "suppressor":
            effect1 = 0.7*p1 - 0.65*p2
            effect2 = 0.6*p2 + 0.35*p3
        elif scenario == "interaction":
            effect1 = 0.65*macro[0]*p1
            effect2 = -0.55*macro[1]*p2
        elif scenario == "nonlinear":
            effect1 = 0.6*(p2*p2-1)
            effect2 = 0.5*(p1*p1-1)
        elif scenario == "cross_lag":
            effect1, effect2 = 0.6*previous[0], -0.55*previous[2]
        elif scenario == "heterogeneous":
            effect1 = (0.7 if macro[2] > 0 else -0.2)*p1
            effect2 = (0.65 if macro[0] > 0 else -0.15)*p3
        elif scenario == "polarization_proxy":
            effect1, effect2 = 0.5*(belief_polarization-0.8), 0.4*belief_polarization*belief_polarization
        # Correlated outcome innovations are an explicit separate mechanism.
        e1, e2 = rng.gauss(0, 0.65), rng.gauss(0, 0.65)
        if scenario == "correlated_noise":
            common = rng.gauss(0, 0.55)
            e1 += common
            e2 += common
        y1 = 0.25*y1 + 0.35*macro[0] - 0.2*macro[1] + 0.15*institutional_trust + 0.1*household_resources + effect1 + e1
        y2 = 0.20*y2 + 0.25*macro[2] + 0.15*macro[1] + 0.1*institutional_stability + 0.1*demographic_education + effect2 + e2
        values = (p1, p2, p3)
        row = PanelRow(
            time=t, macro_growth=macro[0], macro_inflation=macro[1],
            macro_employment=macro[2], institutional_trust=institutional_trust,
            institutional_stability=institutional_stability,
            demographic_education=demographic_education,
            household_resources=household_resources,
            belief_confidence=p1, belief_uncertainty=p2, belief_expectation=p3,
            belief_dispersion=belief_dispersion, belief_skewness=belief_skewness,
            belief_polarization=belief_polarization,
            lag_confidence=previous[0], lag_uncertainty=previous[1],
            lag_expectation=previous[2],
            psych_confidence_sq=p1*p1, psych_uncertainty_sq=p2*p2,
            psych_expectation_sq=p3*p3, psych_confidence_uncertainty=p1*p2,
            psych_confidence_expectation=p1*p3, psych_uncertainty_expectation=p2*p3,
            belief_polarization_sq=belief_polarization*belief_polarization,
            macro_growth_x_confidence=macro[0]*p1,
            macro_inflation_x_uncertainty=macro[1]*p2,
            macro_employment_x_expectation=macro[2]*p3,
            outcome_economic=y1, outcome_financial=y2)
        rows.append(row)
        previous = values
    return rows


def run_dgp_suite(*, n=180, seeds=12, min_train=60, step=4):
    scenarios = ("null", "shared_signal", "independent_dimensions", "suppressor",
                 "interaction", "nonlinear", "cross_lag", "heterogeneous",
                 "correlated_noise", "polarization_proxy")
    cells = []
    for si, scenario in enumerate(scenarios):
        for seed in range(seeds):
            rows = generate_multivariate_panel(n=n, seed=20261216+1000*si+seed, scenario=scenario)
            result = evaluate_multivariate(rows, min_train=min_train, step=step)
            cells.append({"scenario": scenario, "seed": seed, "result": result})
    return {
        "title": "PPM V2 multivariate model-family falsification suite",
        "status": "synthetic_software_stress_test",
        "n": n, "seeds_per_scenario": seeds, "n_scenarios": len(scenarios),
        "n_cells": len(cells), "cells": cells,
        "interpretation": "Tests whether algorithms recover structures injected into declared DGPs; no real-world predictive or causal validity is established.",
    }


if __name__ == "__main__":
    import argparse, json
    from pathlib import Path
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, default=180)
    parser.add_argument("--seeds", type=int, default=12)
    parser.add_argument("--step", type=int, default=4)
    parser.add_argument("--output", default="artifacts/ppm_v2_multivariate.json")
    args = parser.parse_args()
    report = run_dgp_suite(n=args.n, seeds=args.seeds, step=args.step)
    path = Path(args.output)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, indent=2, sort_keys=True)+"\n", encoding="utf-8")
    print(json.dumps({"status": report["status"], "cells": report["n_cells"], "output": str(path)}))
