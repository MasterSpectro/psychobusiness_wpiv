"""Training-window MASE and distributional WIS metrics for PPM V2."""
from __future__ import annotations
import math
from itertools import combinations
from typing import Mapping
from wpiv.ppm_v2_uncertainty import moving_block_bootstrap_mean_ci

def _finite(value, name):
    try:
        x = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{name}_must_be_numeric") from exc
    if not math.isfinite(x):
        raise ValueError(f"{name}_must_be_finite")
    return x

def _common(actuals, forecasts, required=None):
    if not isinstance(actuals, Mapping) or not actuals:
        raise ValueError("actuals_mapping_required")
    if not isinstance(forecasts, Mapping) or len(forecasts) < 2:
        raise ValueError("at_least_two_models_required")
    common = set(actuals)
    for model, values in forecasts.items():
        if not isinstance(values, Mapping):
            raise ValueError(f"model_forecasts_must_be_mapping:{model}")
        common.intersection_update(values)
    for name, values in (required or {}).items():
        if not isinstance(values, Mapping):
            raise ValueError(f"{name}_must_be_mapping")
        common.intersection_update(values)
    origins = sorted(common)
    if not origins:
        raise ValueError("no_common_forecast_origins")
    return origins

def score_mase(actual_by_origin: Mapping, forecasts_by_model: Mapping,
               training_history_by_origin: Mapping, *, seasonal_period: int = 1) -> dict:
    """MASE with a separate seasonal-naive scale from each origin's train window."""
    if isinstance(seasonal_period, bool) or not isinstance(seasonal_period, int) or seasonal_period < 1:
        raise ValueError("seasonal_period_must_be_positive_integer")
    origins = _common(actual_by_origin, forecasts_by_model)
    missing_history = [o for o in origins if o not in training_history_by_origin]
    if missing_history:
        raise ValueError(f"missing_training_history_for_common_origin:{missing_history[0]}")
    actuals = {o: _finite(actual_by_origin[o], f"actual_{o}") for o in origins}
    scales = {}
    for origin in origins:
        history = training_history_by_origin[origin]
        if not isinstance(history, (list, tuple)):
            raise ValueError(f"training_history_must_be_sequence:{origin}")
        values = [_finite(x, f"training_history_{origin}") for x in history]
        if len(values) <= seasonal_period:
            raise ValueError(f"insufficient_training_history_for_seasonal_scale:{origin}")
        scale = sum(abs(values[i] - values[i-seasonal_period])
                    for i in range(seasonal_period, len(values))) / (len(values)-seasonal_period)
        if not math.isfinite(scale) or scale <= 0:
            raise ValueError(f"zero_or_invalid_naive_scale:{origin}")
        scales[origin] = scale
    models = {}
    for model, forecasts in forecasts_by_model.items():
        per_origin = {o: abs(_finite(forecasts[o], f"forecast_{model}_{o}")-actuals[o])/scales[o]
                      for o in origins}
        models[model] = {"mase": sum(per_origin.values())/len(origins),
                         "n_origins": len(origins), "per_origin_mase": per_origin}
    return {"metric":"MASE",
            "definition":"mean per-origin absolute error divided by that origin's training-only seasonal-naive scale",
            "seasonal_period":seasonal_period, "common_origin_count":len(origins),
            "common_origins":origins, "training_only_scale_by_origin":scales,
            "models":models,
            "interpretation":"below_one_means_lower_average_error_than_training_naive_scale",
            "provenance_warning":"caller must verify each training window ends before its forecast origin"}

def _wis_one(actual, median, intervals, model, origin):
    median = _finite(median, f"median_{model}_{origin}")
    if not isinstance(intervals, Mapping) or not intervals:
        raise ValueError(f"at_least_one_central_interval_required:{model}:{origin}")
    parsed=[]
    for raw_level,bounds in intervals.items():
        level=_finite(raw_level, f"nominal_level_{model}_{origin}")
        if not 0 < level < 1:
            raise ValueError(f"nominal_level_must_be_between_zero_and_one:{model}:{origin}")
        if not isinstance(bounds,Mapping) or "lower" not in bounds or "upper" not in bounds:
            raise ValueError(f"interval_requires_lower_and_upper:{model}:{origin}")
        lo=_finite(bounds["lower"],f"lower_{model}_{origin}")
        hi=_finite(bounds["upper"],f"upper_{model}_{origin}")
        if lo>hi:
            raise ValueError(f"interval_lower_exceeds_upper:{model}:{origin}")
        parsed.append((level,lo,hi))
    parsed.sort()
    if len({x[0] for x in parsed}) != len(parsed):
        raise ValueError(f"duplicate_nominal_interval_level:{model}:{origin}")
    for level,lo,hi in parsed:
        if not lo <= median <= hi:
            raise ValueError(f"median_outside_central_interval:{model}:{origin}")
    for inner,outer in zip(parsed,parsed[1:]):
        if outer[1]>inner[1] or outer[2]<inner[2]:
            raise ValueError(f"central_intervals_not_nested:{model}:{origin}")
    components=[]
    for level,lo,hi in parsed:
        alpha=1-level
        score=hi-lo
        if actual<lo: score += (2/alpha)*(lo-actual)
        elif actual>hi: score += (2/alpha)*(actual-hi)
        components.append((alpha/2)*score)
    return (0.5*abs(actual-median)+sum(components))/(len(parsed)+0.5),parsed

def score_wis(actual_by_origin: Mapping, forecasts_by_model: Mapping, *,
              block_length: int|None=None, n_bootstrap: int=2000,
              confidence: float=0.95, seed: int=20270102) -> dict:
    """WIS from explicit median and declared central intervals at each origin."""
    origins=_common(actual_by_origin,forecasts_by_model)
    actuals={o:_finite(actual_by_origin[o],f"actual_{o}") for o in origins}
    models={}; per_model={}; level_sets={}
    for model,forecasts in forecasts_by_model.items():
        scores={}; coverage={}; widths={}; expected=None
        for origin in origins:
            record=forecasts[origin]
            if not isinstance(record,Mapping) or "median" not in record or "intervals" not in record:
                raise ValueError(f"forecast_requires_median_and_intervals:{model}:{origin}")
            value,parsed=_wis_one(actuals[origin],record["median"],record["intervals"],model,origin)
            levels=tuple(x[0] for x in parsed)
            if expected is None: expected=levels
            elif levels!=expected: raise ValueError(f"nominal_interval_levels_must_match_within_model:{model}")
            scores[origin]=value
            for level,lo,hi in parsed:
                coverage.setdefault(level,[]).append(lo<=actuals[origin]<=hi)
                widths.setdefault(level,[]).append(hi-lo)
        level_sets[model]=expected; per_model[model]=scores
        models[model]={"wis":sum(scores.values())/len(origins),"n_origins":len(origins),
                       "per_origin_wis":scores,
                       "interval_diagnostics":{
                           str(level):{"nominal_coverage":level,"empirical_coverage":sum(hits)/len(hits),
                                       "mean_width":sum(widths[level])/len(widths[level]),
                                       "n_intervals":len(hits)}
                           for level,hits in sorted(coverage.items())}}
    if len(set(level_sets.values()))!=1:
        raise ValueError("nominal_interval_levels_must_match_across_models")
    pairwise={}
    for a,b in combinations(forecasts_by_model.keys(),2):
        diffs=[per_model[a][o]-per_model[b][o] for o in origins]
        ci=None
        if block_length is not None:
            ci=moving_block_bootstrap_mean_ci(diffs,block_length=block_length,
                    n_bootstrap=n_bootstrap,confidence=confidence,seed=seed)
        pairwise[f"{a}__vs__{b}"]={"mean_wis_difference":sum(diffs)/len(diffs),
            "definition":f"WIS({a}) - WIS({b}); negative_favors_first_model",
            "n_paired_origins":len(diffs),"bootstrap_ci":ci}
    return {"metric":"WIS","common_origin_count":len(origins),"common_origins":origins,
            "nominal_interval_levels":list(next(iter(level_sets.values()))),"models":models,
            "pairwise_wis_differences":pairwise,
            "interpretation":"lower_is_better; assess_with_coverage_and_interval_width",
            "calibration_warning":"empirical coverage is descriptive and needs sufficient independent origins",
            "provenance_warning":"caller must verify release times and independent chronological calibration"}
