"""Wave-level distributional feature construction for the WP IV study.

This module consumes already harmonised, source-audited rows. It does not
harmonise C1150/C1152, infer survey weights, or establish source availability.
"""
from collections import defaultdict
import math

from .scientific import effective_sample_size, normalized_entropy


def _number(value, name):
    try:
        result = float(value)
    except (TypeError, ValueError, OverflowError):
        raise ValueError(f"{name}:missing_or_non_numeric")
    if not math.isfinite(result):
        raise ValueError(f"{name}:non_finite")
    return result


def _classify_probability_row(row, probability_columns, weight_column):
    values = []
    for column in probability_columns:
        try:
            value = _number(row.get(column), f"probability:{column}")
        except ValueError as exc:
            raise ValueError(str(exc))
        if value < 0 or value > 100:
            raise ValueError("probability:outside_0_100")
        values.append(value)
    if not values:
        raise ValueError("probability:no_bins")
    if abs(sum(values) - 100.0) > 0.02:
        raise ValueError("probability:sum_not_100")
    try:
        weight = _number(row.get(weight_column), "weight")
    except ValueError as exc:
        raise ValueError(str(exc))
    if weight < 0:
        raise ValueError("weight:negative")
    return values, weight


def build_wave_features(
    rows,
    *,
    wave_column,
    probability_columns,
    weight_column,
    instrument_id,
    min_effective_n=1.0,
):
    """Build one auditable feature record per numeric survey wave.

    A0030 is a numeric wave identifier, not a calendar date. Sorting is
    numeric; malformed wave identifiers are counted and excluded explicitly.
    Invalid response rows are counted by reason. A wave below the effective
    sample threshold is returned but marked inadmissible.
    """
    if not probability_columns:
        raise ValueError("probability_columns must not be empty")
    if str(instrument_id).upper() != "C1152":
        raise ValueError("this study pipeline currently accepts C1152 only; no cross-instrument harmonisation is implemented")
    threshold = _number(min_effective_n, "min_effective_n")
    if threshold <= 0:
        raise ValueError("min_effective_n must be positive")

    groups = defaultdict(list)
    missing_wave = 0
    invalid_wave = 0
    for row in rows:
        raw_wave = row.get(wave_column)
        if raw_wave is None or str(raw_wave).strip() == "":
            missing_wave += 1
            continue
        try:
            wave = int(str(raw_wave).strip())
        except (TypeError, ValueError, OverflowError):
            invalid_wave += 1
            continue
        groups[wave].append(row)

    output = []
    for wave in sorted(groups):
        accepted = []
        exclusions = defaultdict(int)
        for row in groups[wave]:
            try:
                values, weight = _classify_probability_row(
                    row, probability_columns, weight_column
                )
            except ValueError as exc:
                exclusions[str(exc)] += 1
                continue
            if weight == 0:
                exclusions["weight:zero"] += 1
                continue
            accepted.append((row, values, weight))

        base = {
            "wave_id": wave,
            "n_input": len(groups[wave]),
            "n_valid": len(accepted),
            "n_excluded": len(groups[wave]) - len(accepted),
            "exclusions": dict(sorted(exclusions.items())),
        }
        if not accepted:
            output.append({
                **base,
                "effective_n": 0.0,
                "admissible": False,
                "admissibility_reason": "no_valid_positive_weight_rows",
            })
            continue

        weights = [item[2] for item in accepted]
        probabilities = [item[1] for item in accepted]
        weight_scale = max(weights)
        scaled_weights = [weight / weight_scale for weight in weights]
        total_weight = sum(scaled_weights)
        if not math.isfinite(total_weight) or total_weight <= 0:
            output.append({
                **base,
                "effective_n": 0.0,
                "admissible": False,
                "admissibility_reason": "invalid_total_weight",
            })
            continue

        distribution = [
            sum(w * p[i] / 100.0 for w, p in zip(scaled_weights, probabilities)) / total_weight
            for i in range(len(probability_columns))
        ]
        individual_entropy = sum(
            w * normalized_entropy([p / 100.0 for p in values])
            for w, values in zip(scaled_weights, probabilities)
        ) / total_weight
        aggregate_entropy = normalized_entropy(distribution)
        gap = aggregate_entropy - individual_entropy
        if gap < -1e-10:
            raise ArithmeticError(f"negative entropy gap for wave {wave}")
        ess = effective_sample_size(weights)
        admissible = ess >= threshold
        output.append({
            **base,
            "effective_n": ess,
            "weighted_distribution": distribution,
            "aggregate_entropy": aggregate_entropy,
            "mean_individual_entropy": individual_entropy,
            "jensen_shannon_gap": max(0.0, gap),
            "admissible": admissible,
            "admissibility_reason": None if admissible else "below_min_effective_n",
        })

    return {
        "n_input_rows": len(rows),
        "n_missing_wave": missing_wave,
        "n_invalid_wave": invalid_wave,
        "n_waves": len(output),
        "probability_instrument": "C1152",
        "features": output,
    }
