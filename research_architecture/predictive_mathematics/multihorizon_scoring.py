"""Per-horizon forecast scoring and paired moving-block uncertainty.

Scores are descriptive. The moving-block bootstrap is an optional uncertainty
summary over ordered forecast origins; it is not a substitute for a design-
appropriate inferential analysis or external validation.
"""
from math import isfinite, sqrt
from random import Random

try:
    from .multihorizon_evaluation import audit_multihorizon_comparison
except ImportError:
    from multihorizon_evaluation import audit_multihorizon_comparison


def _metric(errors, metric):
    if not errors:
        raise ValueError("cannot score an empty sample")
    if metric == "mae":
        return sum(abs(error) for error in errors) / len(errors)
    if metric == "rmse":
        return sqrt(sum(error * error for error in errors) / len(errors))
    raise ValueError("metric must be 'mae' or 'rmse'")


def _percentile(sorted_values, probability):
    if not sorted_values:
        raise ValueError("percentile requires values")
    position = (len(sorted_values) - 1) * probability
    lower = int(position)
    upper = min(lower + 1, len(sorted_values) - 1)
    fraction = position - lower
    return sorted_values[lower] * (1.0 - fraction) + sorted_values[upper] * fraction


def _origin_groups(case_ids, cases_by_id, runs, model, reference, metric):
    grouped = {}
    for case_id in case_ids:
        origin = cases_by_id[case_id]["origin_date"]
        model_error = runs[model][case_id]["prediction"] - runs[model][case_id]["actual"]
        reference_error = (
            runs[reference][case_id]["prediction"]
            - runs[reference][case_id]["actual"]
        )
        grouped.setdefault(origin, {"model": [], "reference": []})
        grouped[origin]["model"].append(model_error)
        grouped[origin]["reference"].append(reference_error)
    return grouped


def _paired_difference(groups, selected_origins, metric):
    model_errors, reference_errors = [], []
    for origin in selected_origins:
        model_errors.extend(groups[origin]["model"])
        reference_errors.extend(groups[origin]["reference"])
    return _metric(model_errors, metric) - _metric(reference_errors, metric)


def _moving_block_interval(groups, metric, *, replicates, block_length, seed):
    origins = sorted(groups)
    count = len(origins)
    if count < 10:
        return {
            "status": "unavailable_insufficient_origins",
            "unique_origins": count,
            "minimum_required_origins": 10,
        }
    if isinstance(replicates, bool) or not isinstance(replicates, int) or replicates < 200:
        raise ValueError("bootstrap_replicates must be an integer >= 200")
    if block_length is None:
        block_length = max(2, int(sqrt(count)))
    if isinstance(block_length, bool) or not isinstance(block_length, int):
        raise ValueError("block_length must be an integer")
    if block_length < 2 or block_length > count:
        raise ValueError("block_length must be between 2 and number of origins")

    rng = Random(seed)
    draws = []
    for _ in range(replicates):
        sampled = []
        while len(sampled) < count:
            start = rng.randrange(count)
            sampled.extend(origins[(start + offset) % count] for offset in range(block_length))
        sampled = sampled[:count]
        draws.append(_paired_difference(groups, sampled, metric))
    draws.sort()
    return {
        "status": "computed_circular_moving_block_bootstrap",
        "unique_origins": count,
        "block_length_origins": block_length,
        "replicates": replicates,
        "seed": seed,
        "confidence_level": 0.95,
        "ci_lower": _percentile(draws, 0.025),
        "ci_upper": _percentile(draws, 0.975),
        "method": "paired circular moving-block percentile bootstrap over ordered origins",
        "caveat": (
            "Approximate dependence adjustment; validity depends on origin spacing, "
            "block length, stationarity/local-stationarity and sample size."
        ),
    }


def score_multihorizon_comparison(
    *, cases, model_runs, horizons=(12, 24, 36, 60),
    reference_models=("B0", "B1"), metric="rmse",
    bootstrap_replicates=1000, block_length=None, seed=20261217,
):
    """Score models separately by horizon on an audited common case set.

    The point-score table contains MAE, RMSE and mean error (bias). Skill is
    reported relative to each declared reference model. Paired uncertainty
    intervals are for the selected metric difference (candidate - reference);
    negative differences favor the candidate.
    """
    if metric not in {"mae", "rmse"}:
        raise ValueError("metric must be 'mae' or 'rmse'")
    if not isinstance(reference_models, (list, tuple)) or not reference_models:
        raise ValueError("reference_models must be a non-empty sequence")
    model_names = tuple(model_runs)
    if len(set(reference_models)) != len(reference_models):
        raise ValueError("reference_models must be unique")
    if any(name not in model_names for name in reference_models):
        raise ValueError("every reference model must exist in model_runs")

    # The audit rejects incomplete or inconsistent comparisons before scoring.
    audit = audit_multihorizon_comparison(
        cases=cases,
        model_runs=model_runs,
        horizons=horizons,
        required_models=model_names,
        dependence_method="block_bootstrap",
    )
    if audit["status"] != "admissible_for_descriptive_comparison":
        return {
            "status": "rejected",
            "audit": audit,
            "scope": "no_scores_computed_for_an inadmissible_comparison",
        }

    cases_by_id = {str(case["case_id"]): case for case in cases}
    # The public input contract is a list of forecast records per model. The
    # audit validates that contract and the common sample; scoring then uses
    # an explicit case_id index so lookup semantics match the audited records.
    indexed_model_runs = {
        model: {str(item["case_id"]): item for item in model_runs[model]}
        for model in model_names
    }
    outputs = {}
    for horizon in horizons:
        case_ids = [
            str(case["case_id"]) for case in cases
            if case["horizon_months"] == horizon
        ]
        scores = {}
        for model in model_names:
            errors = [
                indexed_model_runs[model][case_id]["prediction"]
                - indexed_model_runs[model][case_id]["actual"]
                for case_id in case_ids
            ]
            scores[model] = {
                "n": len(errors),
                "mae": _metric(errors, "mae"),
                "rmse": _metric(errors, "rmse"),
                "mean_error_bias": sum(errors) / len(errors),
            }

        comparisons = {}
        for model in model_names:
            if model in reference_models:
                continue
            comparisons[model] = {}
            for reference in reference_models:
                baseline_score = scores[reference][metric]
                candidate_score = scores[model][metric]
                skill = (
                    None if baseline_score == 0
                    else 1.0 - candidate_score / baseline_score
                )
                groups = _origin_groups(
                    case_ids, cases_by_id, indexed_model_runs, model, reference, metric
                )
                point_difference = candidate_score - baseline_score
                interval = _moving_block_interval(
                    groups, metric,
                    replicates=bootstrap_replicates,
                    block_length=block_length,
                    seed=seed + horizon + sum(ord(char) for char in model + reference),
                )
                comparisons[model][reference] = {
                    "metric": metric,
                    "candidate_minus_reference": point_difference,
                    "skill_score": skill,
                    "negative_difference_favors_candidate": True,
                    "uncertainty": interval,
                }

        outputs[str(horizon)] = {
            "n_cases": len(case_ids),
            "n_unique_origins": len({cases_by_id[cid]["origin_date"] for cid in case_ids}),
            "scores": scores,
            "comparisons": comparisons,
        }

    return {
        "status": "completed_descriptive_scoring",
        "metric_for_paired_comparison": metric,
        "reference_models": list(reference_models),
        "horizons": outputs,
        "audit": audit,
        "interpretation": {
            "skill_score": "1 - candidate_error/reference_error; positive favors candidate",
            "paired_difference": "candidate metric minus reference metric; negative favors candidate",
            "inference": "bootstrap intervals are approximate and must not be treated as causal evidence",
        },
        "scope": "per_horizon_descriptive_scores_with_optional_paired_origin_block_bootstrap",
    }
