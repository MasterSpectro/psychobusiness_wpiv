import math
import pytest
from macro.features import (OLD, NEW, harmonize_probabilities, normalized_entropy,
                            weighted_mean, weighted_population_sd, effective_sample_size)

def test_entropy_uniform_is_one():
    assert normalized_entropy([1/6]*6) == pytest.approx(1.0)

def test_entropy_degenerate_is_zero():
    assert normalized_entropy([1, 0, 0, 0, 0, 0]) == pytest.approx(0.0)

def test_old_instrument_harmonization():
    row = {c: 0 for c in OLD}
    row.update({"c1150_1": 20, "c1150_2": 25, "c1150_3": 10,
                "c1150_4": 10, "c1150_5": 10, "c1150_6": 10,
                "c1150_7": 5, "c1150_8": 10})
    p = harmonize_probabilities(row, 30)
    assert p.sum() == pytest.approx(1.0)
    assert p.tolist() == pytest.approx([0.15, 0.10, 0.10, 0.10, 0.10, 0.45])

def test_new_instrument_harmonization():
    row = {c: 0 for c in NEW}
    row.update({"c1152_1": 20, "c1152_2": 10, "c1152_3": 10,
                "c1152_4": 10, "c1152_5": 10, "c1152_6": 10,
                "c1152_7": 10, "c1152_8": 5, "c1152_9": 5, "c1152_10": 10})
    p = harmonize_probabilities(row, 31)
    assert p.sum() == pytest.approx(1.0)
    assert p.tolist() == pytest.approx([0.20, 0.10, 0.10, 0.10, 0.10, 0.40])

def test_pre_april_2020_wave_rejected():
    assert harmonize_probabilities({c: 10 for c in OLD}, 3) is None

def test_incomplete_probability_allocation_rejected():
    row = {c: 10 for c in OLD}
    assert harmonize_probabilities(row, 30) is None

def test_probability_allocation_over_tolerance_rejected():
    row = {c: 0 for c in OLD}
    row.update({"c1150_1": 25, "c1150_2": 25, "c1150_3": 10,
                "c1150_4": 10, "c1150_5": 10, "c1150_6": 10,
                "c1150_7": 5, "c1150_8": 10})
    assert harmonize_probabilities(row, 30) is None

def test_weighted_sd_and_ess():
    assert weighted_mean([0, 10], [1, 3]) == pytest.approx(7.5)
    assert weighted_population_sd([0, 10], [1, 3]) == pytest.approx(math.sqrt(18.75))
    assert effective_sample_size([1, 3]) == pytest.approx(1.6)

def test_invalid_weights_rejected():
    with pytest.raises(ValueError):
        weighted_mean([1, 2], [1, 0])
