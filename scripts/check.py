"""Targeted checks for public entry points and a disposable installation."""
import json
from math import isclose
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parents[1]
runner = root / "run.py"
install = root / "scripts" / "install.py"


def call(path, *args, payload=None, expected=0):
    result = subprocess.run([sys.executable, "-B", path, *args], capture_output=True,
                            text=True, input=json.dumps(payload) if payload is not None else "")
    if result.returncode != expected:
        raise RuntimeError(f"{path} {args} exited {result.returncode}\n{result.stderr}")
    return result.stdout


def require(test, message):
    if not test:
        raise RuntimeError(message)


print(call(runner, "check").strip())
for query, skill in {
    "identify a song from a short clip": "spectral-fingerprints",
    "relink a moved track": "duplicate-relink",
    "find chorus": "chorus-candidates",
    "detect BPM": "tempo-trajectory",
    "waveform preview": "waveform-overview",
    "phase based onset detection": "phase-onsets",
    "key detection": "key-context",
    "quiet master volume": "gain-chain",
    "beat drift": "beat-grid-audit",
}.items():
    require(call(runner, "find", query).split()[0] == "fmp-" + skill, query)
trace = dict(peaks_dbfs=[-3, -9, -9], expected_db=[-6, 0], tolerance_db=0.1)
levels = json.loads(call(runner, "lab", "gain-chain", "-", payload=trace))["result"]
require(levels["first_mismatch"] is None and levels["net_db"] == -6, "intentional attenuation")
wave = dict(reference=[1, -1], output=[1, 1])
fit = json.loads(call(runner, "lab", "gain-residual", "-", payload=wave))["result"]
require(fit["gain"] == 0 and isclose(fit["relative_residual"], 1, rel_tol=1e-12),
        "Equal RMS does not prove equal waveforms")
call(runner, "lab", "gain-residual", "-", payload=dict(reference=[0], output=[1]), expected=2)

pulse = dict(novelty=[1, 0, 0, 0, 0] * 4, hop_ms=100, min_bpm=60, max_bpm=180)
peaks = json.loads(call(runner, "lab", "autocorrelation-tempogram", "-", payload=pulse))
require([p["bpm"] for p in peaks["result"]["candidates"]] == [120, 60], "pulse ambiguity")
pulse["novelty"] = [1] * 20
call(runner, "lab", "autocorrelation-tempogram", "-", payload=pulse, expected=2)
example = json.loads(call(runner, "timing"))["inputs"]
example["first_frame_ms"] += 17
scores = json.loads(call(runner, "timing", "-", payload=example))["result"]["evaluation"]
require(scores["errors_ms"] == [17]*4, "wrong time reference")
example["frames"] = [[0], [0]]
call(runner, "timing", "-", payload=example, expected=2)
call(runner, "lab", "pitch-frequency", "-", payload={"hz": 0, "a4_hz": 440}, expected=2)

with TemporaryDirectory() as here:
    dest = Path(here) / "installed skills"
    dest.mkdir()
    conflict = dest / "fmp-bin-map"
    conflict.mkdir()
    call(install, "--root", dest, expected=2)
    require(list(dest.iterdir()) == [conflict], "partial install after collision")
    conflict.rmdir()
    call(install, "--root", dest)
    call(install, "--root", dest, "--check")
    entry = dest / "music-processing" / "scripts" / "run.py"
    result = call(entry, "section", "2.1.1")
    require("Cited: fmp-phase-delay" in result and "Related: fmp-sample-integral" in result
            and "§2.1.2 ·" not in result, "section scope and provenance")
    call(entry, "section", "2.1.10", expected=2)
    probe = dict(hz=100, cycles=0.25, min_ms=-2.5, max_ms=7.5)
    delays = json.loads(call(entry, "lab", "phase-delay", "-", payload=probe))["result"]
    require(delays["delays_ms"] == [-2.5, 7.5], "signed inclusive endpoints")
    require("fmp-autocorrelation-tempogram" in call(entry, "flow", "tempo"), "tempo flow")
    require("fmp-beat-grid-audit" in call(entry, "flow", "sync"), "sync flow")
    require("## Check" in call(entry, "show", "pitch-frequency"), "missing instructions")
    call(install, "--root", dest, "--remove")
    require(not list(dest.iterdir()), "stale links")
print("Routing, timing, mixer levels, invalid data, install, collision and removal checks passed.")
