"""Offline conversions on scalar and numeric data."""
import math


def scalar(data, key, *, integer=False, low=0, high=10**12):
    value = data.get(key)
    types = (int,) if integer else (float, int)
    if type(value) not in types or not low <= value <= high:
        raise ValueError(f"{key} must be {'an integer' if integer else 'a number'} in [{low}, {high}]")
    return value


def pitch(data):
    """Convert Hz to nearest MIDI note and cents. Both frequency and reference are in Hz."""
    hz = scalar(data, "hz", low=0.001)
    ref = scalar(data, "a4_hz", low=0.001)
    value = 69 + 12 * math.log2(hz / ref)
    index = math.floor(value + 0.5)
    return {"semitone": index, "cents": round(100 * (value - index), 6),
            "midi_range": 0 <= index <= 127}


def ticks(data):
    """Integrate [start_tick, microseconds_per_quarter] tempo changes from tick zero up to a target."""
    ppqn = scalar(data, "ppqn", integer=True, low=1)
    target = scalar(data, "tick", integer=True)
    changes = data.get("changes")
    if not isinstance(changes, list) or not 1 <= len(changes) <= 10000:
        raise ValueError("Supply 1–10000 tempo changes")
    prior = tempo = total = 0
    for i, pair in enumerate(changes):
        if not isinstance(pair, list) or len(pair) != 2:
            raise ValueError("Use [start_tick, microseconds_per_quarter]")
        start = scalar({"tick": pair[0]}, "tick", integer=True)
        if (not i and start != 0) or (i and start <= prior):
            raise ValueError("Tempo changes must increase from zero")
        total += (min(target, start) - min(target, prior)) * tempo
        prior = start
        tempo = scalar({"tempo": pair[1]}, "tempo", low=1, integer=True)
    total += max(0, target - prior) * tempo
    return {"seconds": total / (ppqn * 1_000_000)}


def envelope(data):
    """Return signed extrema and RMS for nonempty half-open preview buckets of one channel."""
    values = data.get("samples")
    if not isinstance(values, list) or not 1 <= len(values) <= 100000:
        raise ValueError("Expected 1–100000 sample values")
    width = scalar(data, "columns", integer=True, low=1, high=len(values))
    for v in values:
        scalar({"amplitude": v}, "amplitude", low=-10**6, high=10**6)
    out = []
    for i in range(width):
        bucket = values[i*len(values)//width:(i+1)*len(values)//width]
        rms = math.sqrt(math.fsum(x*x for x in bucket) / len(bucket))
        out.append([min(bucket), max(bucket), round(rms, 8)])
    return {"min_max_rms": out}


def alias(data):
    """Map a real tone in Hz to the folded nonnegative frequency at the given sample rate."""
    rate = scalar(data, "rate_hz", integer=True, low=1)
    tone = scalar(data, "tone_hz")
    folded = tone % rate
    return {"folded_hz": min(folded, rate-folded), "above_nyquist": tone > rate/2}


def stft(data):
    """Map a nonnegative frame and one-sided bin to Hz and source time with N/2 center convention."""
    rate = scalar(data, "rate_hz", integer=True, low=1)
    n = scalar(data, "window", integer=True, low=1)
    fft = scalar(data, "fft", integer=True, low=n)
    k = scalar(data, "bin", integer=True, high=fft//2)
    frame = scalar(data, "frame", integer=True)
    hop = scalar(data, "hop", integer=True, low=1)
    left = scalar(data, "left_pad", integer=True)
    start = frame * hop - left
    return {"start_sample": start, "center_seconds": (start + n/2)/rate, "hz": k*rate/fft}


LABS = {
    "fmp-pitch-frequency": (pitch, {"hz": 220, "a4_hz": 440},
                            {"semitone": 57, "cents": 0.0, "midi_range": True}),
    "fmp-midi-clock": (ticks, {"ppqn": 480, "tick": 960, "changes": [[0, 500000], [480, 400000]]},
                       {"seconds": 0.9}),
    "fmp-waveform-overview": (envelope, {"samples": [0, 0, 1, 0, 0, 0, 0, 0], "columns": 2},
                              {"min_max_rms": [[0, 1, 0.5], [0, 0, 0.0]]}),
    "fmp-alias-risk": (alias, {"rate_hz": 24000, "tone_hz": 15000},
                       {"folded_hz": 9000, "above_nyquist": True}),
    "fmp-stft-clock": (stft, {"window": 1024, "fft": 2048, "hop": 240, "rate_hz": 48000,
                               "frame": 2, "bin": 32, "left_pad": 512},
                       {"start_sample": -32, "center_seconds": 0.01, "hz": 750.0}),
}
