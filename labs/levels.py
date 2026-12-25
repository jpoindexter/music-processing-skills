"""Offline level checks for one isolated signal at a time."""
from math import fsum, hypot

from .foundations import scalar


def series(data, key, limit, bound):
    values = data[key]
    if not isinstance(values, list) or not 1 <= len(values) <= limit:
        raise ValueError(f"{key} must contain 1–{limit} numbers")
    for value in values:
        scalar({key: value}, key, low=-bound, high=bound)
    return values


def chain(data):
    """Find the first unexplained level change, numbering transitions from one."""
    taps = series(data, "peaks_dbfs", 128, 1000)
    gains = series(data, "expected_db", 127, 1000)
    tolerance = scalar(data, "tolerance_db", high=1000)
    if len(taps) != len(gains) + 1:
        raise ValueError("Supply one expected gain per transition between taps")
    changes = [b - a for a, b in zip(taps, taps[1:])]
    residuals = [actual - intended for actual, intended in zip(changes, gains)]
    # Avoid flagging decimal meter readings exactly on the tolerance boundary.
    first = next((i for i, x in enumerate(residuals, 1) if abs(x) > tolerance + 1e-12), None)
    return {"changes_db": changes, "unexplained_db": residuals,
            "first_mismatch": first, "net_db": taps[-1] - taps[0],
            "sample_headroom_db": -taps[-1]}


def residual(data):
    """Fit output = gain × reference for aligned linear samples, including polarity."""
    x = series(data, "reference", 65536, 1e6)
    y = series(data, "output", 65536, 1e6)
    if len(x) != len(y):
        raise ValueError("Aligned windows must have the same sample count")
    norm_x, norm_y = hypot(*x), hypot(*y)
    if not norm_x:
        raise ValueError("Silent reference has no identifiable gain")
    if not norm_y:
        return {"gain": 0, "relative_residual": None}
    # Normalize first so a low input level does not vanish in a squared sum.
    ref = [v / norm_x for v in x]
    out = [v / norm_y for v in y]
    projection = fsum(a * b for a, b in zip(ref, out))
    error = hypot(*(b - projection * a for a, b in zip(ref, out)))
    return {"gain": projection * norm_y / norm_x, "relative_residual": error}


LABS = {
    "fmp-gain-chain": (
        chain, {"peaks_dbfs": [-3, -9, -9], "expected_db": [0, 0], "tolerance_db": 0.1},
        {"changes_db": [-6, 0], "unexplained_db": [-6, 0], "first_mismatch": 1,
         "net_db": -6, "sample_headroom_db": 9}),
    "fmp-gain-residual": (
        residual, {"reference": [0.75, -1], "output": [-0.375, 0.5]},
        {"gain": -0.5, "relative_residual": 0.0}),
}
