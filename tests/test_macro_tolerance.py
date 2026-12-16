import pytest

from macro.features import NEW, harmonize_probabilities


def test_probability_sum_tolerance_boundary():
    within = {column: 10.05 for column in NEW}
    outside = {column: 10.11 for column in NEW}
    assert harmonize_probabilities(within, 31) is not None
    assert harmonize_probabilities(outside, 31) is None
