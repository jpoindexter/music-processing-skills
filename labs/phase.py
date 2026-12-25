"""Offline phase checks. The caller supplies the measurement and bounds."""
from math import ceil, cos, floor, hypot, sin, tau
from fractions import Fraction

from .foundations import scalar


def delays(data):
    """Return all delays in an inclusive time range for a measured phase in cycles."""
    hz = scalar(data, "hz", low=0.001, high=1e6)
    cycles = scalar(data, "cycles", low=-1, high=1)
    low = scalar(data, "min_ms", low=-60000, high=60000)
    high = scalar(data, "max_ms", low=low, high=60000)
    # Exact decimal bounds keep an endpoint on the grid without rounding nearby delays in.
    rate, phase = Fraction(str(hz)), Fraction(str(cycles))
    start = ceil(Fraction(str(low)) * rate / 1000 + phase)
    end = floor(Fraction(str(high)) * rate / 1000 + phase)
    if end - start + 1 > 4096:
        raise ValueError("Use a narrower delay interval (up to 4096 candidates)")
    return {"delays_ms": [float(1000 * (k - phase) / rate) for k in range(start, end + 1)]}


def combine(data):
    """Combine same-frequency components with a phase difference in cycles."""
    a = scalar(data, "first_amplitude")
    b = scalar(data, "second_amplitude")
    phase = scalar(data, "cycles", low=-1, high=1)
    # Measure the angle from opposition to preserve exact cancellation at half a cycle.
    angle = tau * (abs(phase) - 0.5)
    amplitude = hypot(a - b * cos(angle), b * sin(angle))
    return {"amplitude": amplitude, "lower": abs(a - b), "upper": a + b}


LABS = {
    "fmp-phase-delay": (
        delays, {"hz": 100, "cycles": -0.25, "min_ms": 0, "max_ms": 15},
        {"delays_ms": [2.5, 12.5]}),
    "fmp-phasor-sum": (
        combine, {"first_amplitude": 3, "second_amplitude": 4, "cycles": 0.25},
        {"amplitude": 5, "lower": 1, "upper": 7}),
}
