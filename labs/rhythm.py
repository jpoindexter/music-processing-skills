"""Numeric chord and rhythm exercises on synthetic feature arrays."""

from math import fsum, hypot, log2, sqrt


def _fields(payload, *names):
    if not isinstance(payload, dict) or payload.keys() != set(names):
        raise ValueError("Expected fields " + ", ".join(names))
    return tuple(payload[name] for name in names)


def _number(x):
    if type(x) not in (float, int) or not 0 <= x <= 1e12:
        raise ValueError("Expected a nonnegative number up to 1e12")
    return x


def _vector(values, limit):
    if not isinstance(values, list) or not 1 <= len(values) <= limit:
        raise ValueError(f"Expected a list of 1 to {limit} numbers")
    return [_number(x) for x in values]


def triads(payload):
    """Score one chroma vector of 12 nonnegative magnitudes ascending from C, root index 0."""
    bins = _vector(_fields(payload, "chroma")[0], 12)
    if len(bins) != 12:
        raise ValueError("Chroma requires 12 values")
    scale = max(bins)
    if not scale:
        return {"winners": [], "score": None, "margin": None}
    unit = [x / scale for x in bins]
    norm = hypot(*unit) * sqrt(3)
    scores = []
    for root in range(12):
        for name, third in (("major", 4), ("minor", 3)):
            value = fsum(unit[(root + offset) % 12] for offset in (0, third, 7))
            scores.append((value / norm, [root, name]))
    best, second = sorted((s for s, _ in scores), reverse=True)[:2]
    return {"winners": [label for s, label in scores if s == best],
            "score": round(best, 9), "margin": round(best - second, 9)}


def flux(payload):
    """Sum weighted positive changes between consecutive magnitude frames, one weight per bin."""
    frames, weights = _fields(payload, "frames", "weights")
    weights = _vector(weights, 4096)
    if not isinstance(frames, list) or not 2 <= len(frames) <= 16384:
        raise ValueError("Supply 2 to 16384 magnitude frames")
    if len(weights) * len(frames) > 262144:
        raise ValueError("Too many spectral values")
    result = []
    previous = None
    for frame in frames:
        current = _vector(frame, len(weights))
        if len(current) != len(weights):
            raise ValueError("Frame dimensions must match weights")
        if previous is not None:
            result.append(fsum(w * max(0, b - a) for a, b, w in zip(previous, current, weights)))
        previous = current
    return {"flux": result}


def beat_path(payload):
    """Find zero-based beats in nonnegative novelty using a target in frames and unit log penalty."""
    novelty, period = _fields(payload, "novelty", "period_frames")
    novelty = _vector(novelty, 2048)
    if _number(period) < 1:
        raise ValueError("Target period must be at least one frame")
    costs = [0] + [log2(d / period) ** 2 for d in range(1, len(novelty))]
    scores, parents = [], []
    for frame, strength in enumerate(novelty):
        best, parent = 0, None
        for i, score in enumerate(scores):
            candidate = score - costs[frame - i]
            if candidate > best:
                best, parent = candidate, i
        scores.append(strength + best)
        parents.append(parent)
    end = max(range(len(scores)), key=scores.__getitem__)
    score = scores[end]
    beats = []
    while end is not None and score:
        beats.append(end)
        end = parents[end]
    return {"beat_frames": beats[::-1], "score": round(score, 9)}


def grid(payload):
    """Match increasing beat arrays in milliseconds earliest first, then count consecutive runs."""
    ref, est, tolerance, length = _fields(payload, "reference_ms", "estimate_ms",
                                         "tolerance_ms", "min_run")
    ref, est = _vector(ref, 16384), _vector(est, 16384)
    _number(tolerance)
    if type(length) is not int or not 1 <= length <= 16384:
        raise ValueError("Run length must be a positive integer up to 16384")
    for times in (ref, est):
        if any(b <= a for a, b in zip(times, times[1:])):
            raise ValueError("Times must increase strictly")
    i = j = run = kept = 0
    errors = []
    while i < len(ref) and j < len(est):
        error = est[j] - ref[i]
        if abs(error) <= tolerance:
            errors.append(error)
            run += 1
            if run == length:
                kept += length
            elif run > length:
                kept += 1
            i += 1
            j += 1
        else:
            run = 0
            if error < 0:
                j += 1
            else:
                i += 1
    total = len(ref) + len(est)
    return {"matches": len(errors), "errors_ms": errors, "continuous_matches": kept,
            "f1": round(2 * len(errors) / total, 9), "continuous_f1": round(2 * kept / total, 9)}


LABS = {
    "fmp-chord-templates": (
        triads, {"chroma": [1, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0]},
        {"winners": [[0, "major"]], "score": 1.0, "margin": 0.333333333}),
    "fmp-spectral-onsets": (
        flux, {"frames": [[8, 1], [5, 4], [4, 2]], "weights": [1, 2]},
        {"flux": [6.0, 0.0]}),
    "fmp-beat-path": (
        beat_path, {"novelty": [1, 0.2, 0.7, 0, 1], "period_frames": 2},
        {"beat_frames": [0, 2, 4], "score": 2.7}),
    "fmp-beat-grid-audit": (
        grid, {"reference_ms": [0, 500, 1000, 1500, 2000, 2500],
               "estimate_ms": [0, 500, 1500, 2000, 2500], "tolerance_ms": 30, "min_run": 3},
        {"matches": 5, "errors_ms": [0, 0, 0, 0, 0], "continuous_matches": 3,
         "f1": 0.909090909, "continuous_f1": 0.545454545}),
}
