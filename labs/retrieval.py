"""Small, deterministic calculations on extracted features and ranking labels."""

from collections import Counter, defaultdict
from math import fsum


def _array(payload, name):
    values = payload.get(name) if isinstance(payload, dict) else None
    if not isinstance(values, list) or not 1 <= len(values) <= 10000:
        raise ValueError(f"{name} must be an array of 1 to 10000 entries")
    return values


def _landmarks(payload, name):
    peaks = set()
    for pair in _array(payload, name):
        if (not isinstance(pair, list) or len(pair) != 2 or
                any(type(x) is not int or not 0 <= x < 2**31 for x in pair)):
            raise ValueError(f"{name} requires nonnegative [frame, bin] integer pairs below 2^31")
        peaks.add(tuple(pair))
    return peaks


def fingerprint_offset(payload):
    """Vote for signed reference minus query offsets in frames from unique [frame, bin] pairs on one grid."""
    query = _landmarks(payload, "query")
    postings = defaultdict(list)
    for frame, band in _landmarks(payload, "reference"):
        postings[band].append(frame)
    if sum(len(postings[band]) for _, band in query) > 250000:
        raise ValueError("Too many matching peak pairs, use a smaller excerpt")
    votes = Counter(t - frame for frame, band in query for t in postings[band])
    best = max(votes.values(), default=0)
    return {
        "offsets_frames": sorted(t for t, hits in votes.items() if hits == best),
        "hits": best,
        "query_fraction": best / len(query),
    }


def _ids(payload, name):
    items = _array(payload, name)
    if any(not isinstance(x, str) or not 1 <= len(x) <= 128 or not x.strip() for x in items):
        raise ValueError(f"{name} requires nonblank recording IDs of up to 128 characters")
    if len(set(items)) != len(items):
        raise ValueError(f"{name} must contain distinct IDs")
    return items


def retrieval_evaluation(payload):
    """Score one ordered ranking of recording IDs against all relevant IDs at a one-based cutoff."""
    ranking = _ids(payload, "ranking")
    relevant = set(_ids(payload, "relevant"))
    cutoff = payload.get("cutoff")
    if type(cutoff) is not int or not 1 <= cutoff <= len(ranking):
        raise ValueError("cutoff must be an integer from 1 through the ranking length")
    hits = [rank for rank, item in enumerate(ranking, 1) if item in relevant]
    at_cutoff = sum(rank <= cutoff for rank in hits)
    return {
        "precision_at_cutoff": at_cutoff / cutoff,
        "recall_at_cutoff": at_cutoff / len(relevant),
        "average_precision": fsum(i / rank for i, rank in enumerate(hits, 1)) / len(relevant),
    }


def hpss_masks(payload):
    """Compute soft masks from paired nonnegative harmonic and percussive magnitudes, splitting silence equally."""
    harmonic = _array(payload, "harmonic")
    percussive = _array(payload, "percussive")
    if len(harmonic) != len(percussive):
        raise ValueError("Both magnitude arrays must have equal length")
    weights = []
    for h, p in zip(harmonic, percussive):
        if any(type(x) not in (int, float) or not 0 <= x <= 1e308 for x in (h, p)):
            raise ValueError("Each magnitude must be a number between zero and 1e308")
        scale = max(h, p)
        weights.append((h / scale) / (h / scale + p / scale) if scale else 0.5)
    return {"harmonic_mask": weights, "percussive_mask": [1 - w for w in weights]}


LABS = {
    "fmp-fingerprint-offset": (
        fingerprint_offset,
        {"query": [[1, 7], [5, 9]], "reference": [[2, 7], [12, 7], [16, 9]]},
        {"offsets_frames": [11], "hits": 2, "query_fraction": 1.0},
    ),
    "fmp-retrieval-evaluation": (
        retrieval_evaluation,
        {"ranking": ["A", "B", "C", "D"], "relevant": ["B", "D"], "cutoff": 2},
        {"precision_at_cutoff": 0.5, "recall_at_cutoff": 0.5, "average_precision": 0.5},
    ),
    "fmp-hpss-masks": (
        hpss_masks,
        {"harmonic": [6, 0, 1], "percussive": [2, 0, 3]},
        {"harmonic_mask": [0.75, 0.5, 0.25], "percussive_mask": [0.25, 0.5, 0.75]},
    ),
}
