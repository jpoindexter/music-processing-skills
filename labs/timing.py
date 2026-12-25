"""A small end-to-end timing experiment over precomputed feature frames."""
from .rhythm import flux, beat_path, grid


def analyze(data):
    if not isinstance(data, dict) or data.keys() != EXAMPLE.keys():
        raise ValueError("Expected exactly these keys: " + ", ".join(EXAMPLE))
    for key in ("first_frame_ms", "hop_ms", "target_bpm"):
        value = data[key]
        if type(value) not in (float, int) or not 0 <= value <= 1e12:
            raise ValueError(f"Bad {key}")
    hop, bpm = data["hop_ms"], data["target_bpm"]
    if not hop or not bpm or not 0 < hop * bpm <= 60000:
        raise ValueError("Use positive hop and tempo with at least one frame per beat")
    if not isinstance(data["frames"], list) or len(data["frames"]) > 2048:
        raise ValueError("Use at most 2048 frames")
    changes = flux({"frames": data["frames"], "weights": data["weights"]})["flux"]
    maximum = max(changes)
    if not maximum:
        raise ValueError("No positive spectral change. Cannot infer beat locations.")
    # Each difference describes the later frame. The leading zero preserves the original clock.
    novelty = [0] + [v/maximum for v in changes]
    path = beat_path({"novelty": novelty, "period_frames": 60000 / (hop * bpm)})
    stamps = [data["first_frame_ms"] + i * hop for i in path["beat_frames"]]
    scores = grid({"estimate_ms": stamps, "reference_ms": data["reference_ms"],
                   "tolerance_ms": data["tolerance_ms"], "min_run": data["min_run"]})
    return {"estimated_ms": stamps, "evaluation": scores}


EXAMPLE = {"frames": [[0], [1], [0], [1], [0], [1], [0], [1]], "weights": [1],
           "first_frame_ms": 0, "hop_ms": 250, "target_bpm": 120,
           "reference_ms": [250, 750, 1250, 1750], "tolerance_ms": 30, "min_run": 3}
