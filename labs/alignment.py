"""Small reference calculations for synchronization and segmentation."""

from collections import Counter
from fractions import Fraction


def _list(payload, key, limit):
    value = payload.get(key) if isinstance(payload, dict) else None
    if not isinstance(value, list) or len(value) > limit:
        raise ValueError(f"{key} must be an array of at most {limit} items")
    return value


def _number(value):
    if type(value) not in (int, float) or not 0 <= value <= 1e100:
        raise ValueError("Expected a finite nonnegative number at most 1e100")
    return value


def global_dtw(payload):
    """Align a nonnegative costs matrix up to 256 by 256 using zero-based frame pairs and diagonal tie priority."""
    costs = _list(payload, "costs", 256)
    if not costs or not isinstance(costs[0], list) or not 1 <= len(costs[0]) <= 256:
        raise ValueError("Provide 1 to 256 rows with 1 to 256 costs each")
    width = len(costs[0])
    total = [[float("inf")] * (width + 1) for _ in range(len(costs) + 1)]
    total[0][0] = 0

    def previous(i, j):
        return min(((i-1, j-1), (i-1, j), (i, j-1)), key=lambda p: total[p[0]][p[1]])

    for i, row in enumerate(costs, 1):
        if not isinstance(row, list) or len(row) != width:
            raise ValueError("Every cost row must have equal length")
        for j, value in enumerate(row, 1):
            a, b = previous(i, j)
            total[i][j] = total[a][b] + _number(value)

    path = []
    i, j = len(costs), width
    while i and j:
        path.append([i-1, j-1])
        i, j = previous(i, j)
    return {"cost": total[-1][-1], "path": path[::-1], "length": len(path)}


def _scores(matches, predicted, reference):
    return {
        "matches": matches,
        "extras": predicted - matches,
        "misses": reference - matches,
        "precision": matches / predicted if predicted else None,
        "recall": matches / reference if reference else None,
        "f1": 2 * matches / (predicted + reference) if predicted + reference else None,
    }


def evaluate_boundaries(payload):
    """Match reference and predicted times once each within inclusive tolerance, all in seconds. Undefined scores are null."""
    def times(key):
        return sorted(Fraction(str(_number(t))) for t in _list(payload, key, 10000))

    reference = times("reference")
    predicted = times("predicted")
    tolerance = Fraction(str(_number(payload.get("tolerance"))))
    i = j = matches = 0
    while i < len(reference) and j < len(predicted):
        delta = reference[i] - predicted[j]
        if abs(delta) <= tolerance:
            matches += 1
            i += 1
            j += 1
        elif delta < 0:
            i += 1
        else:
            j += 1
    return _scores(matches, len(predicted), len(reference))


def evaluate_labels(payload):
    """Compare reference and predicted string labels on a shared frame grid via unordered pairs. Undefined scores are null."""
    reference = _list(payload, "reference", 10000)
    predicted = _list(payload, "predicted", 10000)
    if not reference or len(reference) != len(predicted):
        raise ValueError("Use two equally long nonempty frame lists")
    for labels in (reference, predicted):
        if any(not isinstance(t, str) or not 1 <= len(t) <= 128 for t in labels):
            raise ValueError("Labels must be strings of 1 to 128 characters")

    def pairs(items):
        return sum(n * (n - 1) // 2 for n in Counter(items).values())

    return _scores(pairs(zip(reference, predicted)), pairs(predicted), pairs(reference))


LABS = {
    "fmp-global-dtw": (
        global_dtw,
        {"costs": [[1, 0, 9], [9, 8, 2]]},
        {"cost": 3, "path": [[0, 0], [0, 1], [1, 2]], "length": 3},
    ),
    "fmp-evaluate-boundaries": (
        evaluate_boundaries,
        {"reference": [5, 10], "predicted": [4.9, 5.1, 10.2], "tolerance": 0.25},
        {"matches": 2, "extras": 1, "misses": 0, "precision": 2/3, "recall": 1, "f1": 0.8},
    ),
    "fmp-evaluate-section-labels": (
        evaluate_labels,
        {"reference": ["a", "a", "a", "b"], "predicted": ["x", "x", "y", "z"]},
        {"matches": 1, "extras": 0, "misses": 2, "precision": 1, "recall": 1/3, "f1": 0.5},
    ),
}
