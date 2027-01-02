"""Multiple-testing adjustments for pre-specified families of p-values."""


def holm_adjust_p_values(p_values):
    """Return Holm-Bonferroni adjusted p-values in the original input order.

    Undefined values (None) are excluded from the family and remain None.
    The caller is responsible for defining a scientifically coherent family.
    """
    if not isinstance(p_values, (list, tuple)):
        raise ValueError("p_values must be a list or tuple")
    valid = []
    for index, value in enumerate(p_values):
        if value is None:
            continue
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"p_values[{index}] must be a number or None")
        if not 0.0 <= value <= 1.0:
            raise ValueError(f"p_values[{index}] must be between 0 and 1")
        valid.append((index, float(value)))
    family_size = len(valid)
    adjusted = [None] * len(p_values)
    running_max = 0.0
    for rank, (index, value) in enumerate(sorted(valid, key=lambda item: item[1])):
        candidate = min(1.0, (family_size - rank) * value)
        running_max = max(running_max, candidate)
        adjusted[index] = running_max
    return adjusted
