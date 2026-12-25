#!/usr/bin/env python3
"""Search playbooks, assemble a workflow, or execute a small offline calculation."""
import argparse
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from labs import LABS, timing
from section_map import lookup, section_map

AREAS = ["Events, pitch and waveforms", "Sampling and spectra", "Alignment and synchronization",
         "Sections and repeats", "Harmony and chord models", "Onsets, tempo and beat tracking",
         "Recording search and library identity", "Source separation and melody"]
FLOWS = {
    "levels": "level-units gain-chain signal-clock gain-residual mono-fold",
    "tempo": "spectral-onsets autocorrelation-tempogram fourier-tempogram pulse-levels tempo-trajectory beat-path beat-grid-audit",
    "sync": "signal-clock stft-clock spectral-onsets pulse-levels tempo-trajectory beat-path beat-grid-audit downbeat-phase",
    "previews": "signal-clock mono-fold waveform-overview spectrogram-scale stft-clock",
    "relink": "version-policy spectral-fingerprints fingerprint-offset duplicate-relink",
    "key": "calibrate-tuning pool-pitch-bands fold-chroma key-context chord-ambiguity",
    "crates": "version-policy crate-retrieval retrieval-evaluation",
    "phrases": "choose-structure-features read-self-similarity checkerboard-novelty section-hierarchy evaluate-boundaries",
    "align": "condition-chroma build-alignment-cost global-dtw repeat-navigation transfer-playhead",
    "chords": "fold-chroma chord-templates chord-emissions chord-transitions viterbi-chords chord-evaluation",
    "separate": "separation-target hpss-medians hpss-masks masked-reconstruction hpss-feature-test",
    "midi": "midi-events midi-clock piano-roll score-roundtrip",
    "identify": "fingerprint-calibration spectral-fingerprints fingerprint-index landmark-pairs fingerprint-offset",
}
HINTS = {
    "phase-delay": "phase delay cycles milliseconds possible delays",
    "phasor-sum": "coherent amplitude phasor sum destructive interference",
    "spectrum-energy": "parseval power weighting real spectrum",
    "gain-chain": "quiet output low volume master level loss attenuation gain staging",
    "gain-residual": "polarity inversion null test gain matching waveform difference",
    "autocorrelation-tempogram": "periodicity lag autocorrelation estimate bpm novelty peaks",
    "ranking-ties": "tied rank cutoff ranking ties",
    "interference": "pulsating bass amplitude beating tones",
    "propagation-delay": "mic speaker distance microphone delay",
    "fft-workload": "FFT performance cost load workload",
    "spectral-fingerprints": "identify song recording short clip audio fingerprint fingerprinting shazam song detection",
    "chorus-candidates": "find chorus choruses hook repeated highlight",
    "tempo-trajectory": "detect estimate BPM song tempo detection changes drifting tempo variable tempo wobble",
    "global-dtw": "dtw dynamic time warping",
    "separation-target": "stems stem separation vocals isolate split source",
    "viterbi-chords": "chord changes detect chords chord recognition",
    "spectrogram-scale": "spectrogram resolution",
    "phase-onsets": "phase based onset",
    "energy-onsets": "energy based onset",
    "spectral-onsets": "spectral flux",
    "complex-onsets": "complex domain",
    "pick-onsets": "onset detection peak picking",
    "beat-grid-audit": "beat drift beats out of sync DJ beatmatching matching bpm kicks off grid",
    "pulse-levels": "BPM doubled halved half double tempo",
    "duplicate-relink": "relink moved song files disconnected external drive missing track",
    "key-context": "detect key detection key signature song key identification",
    "crate-retrieval": "smart crate similar tracks automatic playlist suggestions",
    "waveform-overview": "waveform previews playlist rows flat waveform bar",
    "downbeat-phase": "bar numbers downbeats thick lines",
    "hpss-medians": "separate drums harmonic percussive split",
}
STOP = set("a an and at by do for from how i in is it me my of on the to with why find fix check using please can you".split())


def words(text):
    return [v for v in re.findall(r"[a-z0-9]+", text.lower()) if v not in STOP]


def skill_id(value):
    return value if value.startswith("fmp-") else "fmp-" + value


def read_catalog():
    result = {}
    for path in sorted((ROOT / "skills").glob("fmp-*/SKILL.md")):
        front, body = path.read_text(encoding="utf-8").split("---\n")[1:]
        sid = path.parent.name
        if not front.startswith(f"name: {sid}\n"):
            raise ValueError(f"Check the name in {path}")
        section = re.search(r"§([1-8](?:\.\d+)*) · PDF (\d+)–(\d+)", body)
        if not section:
            raise ValueError(f"Missing source range in {sid}")
        result[sid] = dict(id=sid, title=body.splitlines()[1][2:], section=section[1],
                           pages=list(map(int, section.groups()[1:])), body=body.strip(),
                           tags=body.split("Keywords — ")[-1].strip(), lab=sid in LABS)
    if not result:
        raise ValueError("No skill folders found. Use a full checkout.")
    return result


def rank(rows, query):
    terms = set(words(query))
    matches = []
    for r in rows.values():
        slug = r["id"][4:]
        titles = set(words(slug + " " + r["title"]))
        tags = set(words(r["tags"] + " " + HINTS.get(slug, "")))
        desc = set(words(r["body"].splitlines()[2]))
        score = sum(6 if w in titles else 4 if w in tags else 2 if w in desc else 0 for w in terms)
        score += 5 * len(terms.intersection(words(HINTS.get(slug, ""))))
        if slug == "midi-clock" and "midi" in terms and terms.intersection({"tempo", "ppqn", "ticks"}):
            score += 20
        if query.lower() in (slug, r["id"]):
            score += 100
        if score:
            matches.append((-score, r["id"]))
    return [rows[sid] for score, sid in sorted(matches)]


def compute(sid, raw=None):
    if sid not in LABS:
        raise ValueError("No numeric lab for this skill. See 'labs' or use 'show'.")
    func, example, expected = LABS[sid]
    payload = example if raw is None else json.loads(raw)
    if not isinstance(payload, dict) or payload.keys() != example.keys():
        raise ValueError("Expected exactly these keys: " + ", ".join(example))
    result = func(payload)
    if raw is None and result != expected:
        raise ValueError(f"Unexpected example result for {sid}: {result}")
    return dict(id=sid, purpose=func.__doc__, example=raw is None, inputs=payload, result=result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="mode", required=True)
    sub.add_parser("list").add_argument("--chapter", type=int, choices=range(1, 9))
    sub.add_parser("section", help="find cited and related procedures by number").add_argument("number")
    sub.add_parser("labs")
    sub.add_parser("find").add_argument("query", nargs="+")
    sub.add_parser("show").add_argument("skill")
    sub.add_parser("flow").add_argument("name", choices=sorted(FLOWS))
    lab = sub.add_parser("lab")
    lab.add_argument("skill")
    lab.add_argument("payload", nargs="?", help="JSON object or - for stdin. Omit for a checked example.")
    sub.add_parser("timing", help="spectral frames → beat path → reference scores").add_argument(
        "payload", nargs="?", help="JSON, - for stdin, or omit for a synthetic example")
    sub.add_parser("check")
    args = parser.parse_args()
    try:
        rows = read_catalog()
        if args.mode in ("lab", "timing"):
            raw = sys.stdin.read(2_000_001) if args.payload == "-" else args.payload
            if raw is not None and len(raw) > 2_000_000:
                raise ValueError("Use at most two million characters")
            if args.mode == "timing":
                payload = timing.EXAMPLE if raw is None else json.loads(raw)
                output = {"example": raw is None, "result": timing.analyze(payload)}
                if raw is None:
                    output["inputs"] = payload
            else:
                output = compute(skill_id(args.skill), raw)
            print(json.dumps(output, indent=2, allow_nan=False))
            return
        if args.mode == "section":
            print(lookup(rows, args.number))
            return
        if args.mode == "check":
            section_map(rows)
            if timing.analyze(timing.EXAMPLE)["estimated_ms"] != timing.EXAMPLE["reference_ms"]:
                raise ValueError("Timing pipeline shifted the event clock")
            for sid, r in rows.items():
                if any(k not in r["body"] for k in ("## Check", "## Watch for", "## Deliver", "Keywords — ")):
                    raise ValueError("Incomplete skill " + sid)
            for names in FLOWS.values():
                for name in names.split():
                    if skill_id(name) not in rows:
                        raise ValueError("Unknown step " + name)
            for sid in LABS:
                if sid not in rows:
                    raise ValueError("Orphan lab " + sid)
                compute(sid)
            print(f"{len(rows)} skill records · {len(FLOWS)} flows linked · {len(LABS)} numeric examples passed")
            return
        if args.mode == "flow":
            for i, slug in enumerate(FLOWS[args.name].split(), 1):
                r = rows[skill_id(slug)]
                print(f"{i}. {r['id']} — {r['title']}\n   {r['body'].split('## Deliver')[1].split('##')[0].strip()}")
            return
        if args.mode == "show":
            sid = skill_id(args.skill)
            if sid not in rows:
                raise ValueError("Unknown skill. Use 'find' or 'list'.")
            print(rows[sid]["body"])
            if sid in LABS:
                print(f"\nNumeric example: python3 run.py lab {sid}")
            return
        if args.mode == "find":
            selected = rank(rows, " ".join(args.query))[:5]
            if not selected:
                parser.error("No matching terms. Try 'list' or a different task.")
        elif args.mode == "labs":
            selected = [rows[sid] for sid in LABS]
        else:
            selected = [r for r in rows.values() if not args.chapter or r["section"].startswith(str(args.chapter))]
            selected.sort(key=lambda r: r["pages"])
        for r in selected:
            print(f"{r['id']:<34} §{r['section']:<11} {r['title']}")
    except (ValueError, ArithmeticError, RecursionError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
