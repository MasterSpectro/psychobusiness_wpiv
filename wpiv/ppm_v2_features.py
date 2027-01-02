"""Research-only PPM V2 aggregate feature construction.

This module consumes already-vetted CES rows; it does not authenticate vintages,
decode special values, establish survey design variance, or authorize estimation.
"""
from __future__ import annotations

from datetime import datetime
import math
from typing import Iterable, Mapping, Sequence


def _finite_float(value, field: str) -> float:
    try:
        result = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{field}: non_numeric") from exc
    if not math.isfinite(result):
        raise ValueError(f"{field}: non_finite")
    return result


def _entropy(probabilities: Sequence[float]) -> float:
    k = len(probabilities)
    if k < 2:
        raise ValueError("at_least_two_probability_bins_required")
    return -sum(p * math.log(p) for p in probabilities if p > 0) / math.log(k)


def kish_effective_sample_size(weights: Sequence[float]) -> float:
    ws = [_finite_float(w, "weight") for w in weights]
    if not ws or any(w <= 0 for w in ws):
        raise ValueError("weights_must_be_nonempty_finite_and_positive")
    total = sum(ws)
    squares = sum(w * w for w in ws)
    if not math.isfinite(total) or not math.isfinite(squares) or squares <= 0:
        raise ValueError("weight_totals_must_be_finite")
    return total ** 2 / squares


def build_wave_features(
    rows: Iterable[Mapping[str, object]],
    probability_columns: Sequence[str],
    weight_column: str,
    bin_representatives: Sequence[float] | None = None,
    sum_tolerance: float = 0.0002,
) -> dict:
    """Build one wave-level feature record with a single shared valid-row set.

    Probability inputs are CES points on [0,100]. Invalid rows are excluded
    with one primary reason. No renormalization of malformed probability rows.
    Scalar expectation features are omitted unless bin representatives are
    explicitly supplied and validated.
    """
    columns = list(probability_columns)
    if len(columns) < 2 or len(set(columns)) != len(columns):
        raise ValueError("at_least_two_unique_probability_columns_required")
    if not math.isfinite(sum_tolerance) or sum_tolerance < 0:
        raise ValueError("sum_tolerance_must_be_finite_and_nonnegative")
    reps = None
    if bin_representatives is not None:
        reps = [_finite_float(x, "bin_representative") for x in bin_representatives]
        if len(reps) != len(columns):
            raise ValueError("bin_representatives_length_mismatch")

    valid = []
    excluded: dict[str, int] = {}
    for row in rows:
        try:
            raw = [_finite_float(row[c], c) for c in columns]
        except KeyError:
            reason = "missing_column"
        except ValueError as exc:
            reason = str(exc).split(":")[-1].strip()
        else:
            if any(x < 0 or x > 100 for x in raw):
                reason = "outside_0_100"
            elif abs(sum(raw) / 100.0 - 1.0) > sum_tolerance:
                reason = "sum_not_100"
            else:
                try:
                    weight = _finite_float(row[weight_column], weight_column)
                except KeyError:
                    reason = "missing_weight"
                except ValueError as exc:
                    reason = str(exc).split(":")[-1].strip() + "_weight"
                else:
                    if weight <= 0:
                        reason = "non_positive_weight"
                    else:
                        # Close only the tiny rounding residual admitted by the documented tolerance.
                        # Rows outside tolerance are excluded; this is not a repair of malformed answers.
                        mass = sum(raw) / 100.0
                        valid.append(([ (x / 100.0) / mass for x in raw ], weight))
                        continue
        excluded[reason] = excluded.get(reason, 0) + 1

    if not valid:
        raise ValueError("no_valid_rows")
    total_weight = sum(w for _, w in valid)
    if not math.isfinite(total_weight) or total_weight <= 0:
        raise ValueError("invalid_total_weight")
    alpha = [w / total_weight for _, w in valid]
    q = [sum(a * p[j] for a, (p, _) in zip(alpha, valid)) for j in range(len(columns))]
    h_within = sum(a * _entropy(p) for a, (p, _) in zip(alpha, valid))
    h_between = _entropy(q)
    js_gap = h_between - h_within
    if js_gap < -1e-10 or js_gap > 1 + 1e-10:
        raise ArithmeticError("jensen_shannon_gap_out_of_bounds")
    js_gap = min(1.0, max(0.0, js_gap))

    result = {
        "n_valid": len(valid),
        "n_excluded": sum(excluded.values()),
        "exclusions": excluded,
        "weight_sum": total_weight,
        "effective_sample_size": kish_effective_sample_size([w for _, w in valid]),
        "accepted_rows_closed_for_rounding": True,
        "mean_probability_vector": q,
        "mean_within_entropy": h_within,
        "aggregate_entropy": h_between,
        "jensen_shannon_disagreement": js_gap,
    }
    if reps is not None:
        individual_means = [sum(pj * r for pj, r in zip(p, reps)) for p, _ in valid]
        mu = sum(a * m for a, m in zip(alpha, individual_means))
        variance = sum(a * (m - mu) ** 2 for a, m in zip(alpha, individual_means))
        result["mean_implied_expectation"] = mu
        result["between_respondent_expectation_variance"] = variance
    else:
        result["mean_implied_expectation"] = None
        result["between_respondent_expectation_variance"] = None
    return result


def assert_no_lookahead(origin_timestamp: str, predictor_release_timestamps: Sequence[str]) -> None:
    """Reject any predictor released after an offset-aware forecast origin."""
    def parse(value: str) -> datetime:
        try:
            dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
        except (TypeError, ValueError) as exc:
            raise ValueError("timestamps_must_be_iso8601") from exc
        if dt.tzinfo is None or dt.utcoffset() is None:
            raise ValueError("timestamps_must_include_timezone")
        return dt

    origin = parse(origin_timestamp)
    for stamp in predictor_release_timestamps:
        if parse(stamp) > origin:
            raise ValueError("predictor_unavailable_at_forecast_origin")
