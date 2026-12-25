"""Small offline checks for repeating events and interfering tones."""
from math import ceil, floor, fsum, log2

from .foundations import scalar


def tempo(data):
    """Rank recurring lags in one local nonnegative onset-strength window, at integer frame resolution."""
    hop = scalar(data, "hop_ms", low=0.01, high=1000)
    low = scalar(data, "min_bpm", low=1, high=1000)
    high = scalar(data, "max_bpm", low=low, high=1000)
    x = data.get("novelty")
    if not isinstance(x, list) or not 4 <= len(x) <= 16384:
        raise ValueError("Use 4–16384 novelty samples")
    for value in x:
        scalar({"strength": value}, "strength")
    start = ceil(60000 / (high*hop))
    end = min(floor(60000 / (low*hop)), len(x)//2)
    if start > end:
        raise ValueError("Need at least two periods at an integer lag within the tempo range")
    if (end-start+1) * len(x) > 4_000_000:
        raise ValueError("Use a shorter window or a narrower BPM range")
    if min(x) == max(x):
        raise ValueError("Constant novelty gives no timing evidence")
    scores = {}
    for lag in range(start, end+1):
        scores[lag] = fsum(x[i] * x[i-lag] for i in range(lag, len(x)))
    # Rank by raw support. Keep the overlap-adjusted score so long lags can be compared.
    peaks = []
    for lag, score in scores.items():
        if score <= 0 or score < max(scores.get(lag-1, 0), scores.get(lag+1, 0)):
            continue
        pairs = sum(x[i] > 0 and x[i-lag] > 0 for i in range(lag, len(x)))
        if pairs < 2:
            continue
        peaks.append({"lag_frames": lag, "bpm": round(60000/(lag*hop), 6),
                      "pairs": pairs, "sum": score, "mean": score/(len(x)-lag)})
    peaks.sort(key=lambda p: (-p["sum"], p["lag_frames"]))
    return {"candidates": peaks[:5], "peaks": len(peaks)}


def interference(data):
    """Predict how often two fixed frequency components reinforce each other, independent of song BPM."""
    a = scalar(data, "first_hz", low=0.001, high=1e6)
    b = scalar(data, "second_hz", low=0.001, high=1e6)
    diff = abs(a-b)
    return {"separation_hz": diff, "envelope_period_ms": 1000/diff if diff else None}


def workload(data):
    """Estimate steady radix-two FFT calls and a relative work index, not execution time."""
    rate = scalar(data, "rate_hz", integer=True, low=1)
    hop = scalar(data, "hop", integer=True, low=1)
    streams = scalar(data, "streams", integer=True, low=1)
    size = scalar(data, "fft_size", integer=True, low=2)
    if size & (size-1):
        raise ValueError("fft_size must be a power of two")
    calls = rate * streams / hop
    return {"calls_per_second": calls, "relative_work": calls * size * log2(size)}


LABS = {
    "fmp-autocorrelation-tempogram": (
        tempo, {"novelty": [1, 0, 0, 0] * 4, "hop_ms": 125, "min_bpm": 60, "max_bpm": 180},
        {"candidates": [
            {"lag_frames": 4, "bpm": 120.0, "pairs": 3, "sum": 3.0, "mean": 0.25},
            {"lag_frames": 8, "bpm": 60.0, "pairs": 2, "sum": 2.0, "mean": 0.25}],
         "peaks": 2}),
    "fmp-interference": (interference, {"first_hz": 100, "second_hz": 102},
                         {"separation_hz": 2, "envelope_period_ms": 500.0}),
    "fmp-fft-workload": (workload, {"rate_hz": 48000, "hop": 480, "streams": 4, "fft_size": 1024},
                         {"calls_per_second": 400.0, "relative_work": 4096000.0}),
}
