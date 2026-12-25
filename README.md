# Music Processing Skills

Diagnose a beat grid, verify a moved track before relinking it, build a waveform preview, or measure the quality of a song search. This toolkit pairs **200 task-specific skills** with a local runner, **13 workflows** and **22 numerical labs**. Use it from a terminal or an agent that reads SKILL.md files.

[Browse all procedures](CATALOG.md) · [Find a section](SECTIONS.md) · [Read the dispatcher](skills/music-processing/SKILL.md) · [See the source and coverage notes](COVERAGE.md)

## Start in a terminal

Use Python 3.10 or newer. No packages, account, audio device, PDF or network connection are needed after cloning.

```sh
git clone https://github.com/jpoindexter/music-processing-skills.git
cd music-processing-skills
python3 run.py find "why do my beats drift"
python3 run.py flow sync
python3 run.py show beat-grid-audit
python3 run.py timing
```

The last command runs a small experiment. It measures positive changes in spectral magnitudes, estimates a beat path around a supplied tempo and compares it with four known timestamps. The expected times are 250, 750, 1250 and 1750 ms. Try the same calculation with measured features.

```sh
python3 run.py timing - <<'JSON'
{
  "frames": [[0],[1],[0],[1],[0],[1],[0],[1]],
  "weights": [1], "first_frame_ms": 17, "hop_ms": 250,
  "target_bpm": 120, "reference_ms": [250,750,1250,1750],
  "tolerance_ms": 30, "min_run": 3
}
JSON
```

Each estimated beat is **17 ms late**, even though all four are within tolerance. Inspect the signed errors as well as the match rate. The input is a small numeric fixture. For your own data, use up to 2,048 ordered frames of nonnegative magnitudes, one nonnegative weight per bin, a shared output clock and independent reference beats. A positive change belongs to the later frame. The runner normalizes by the largest change, uses a fixed tempo prior and rejects flat input. It does not decode tracks, estimate audibility or make changes to a library.

## When you don't know the tempo

Run `python3 run.py flow tempo` for the procedure. Try the calculator with one onset-strength sample every 100 ms and a pulse every five frames.

```sh
python3 run.py lab autocorrelation-tempogram - <<'JSON'
{"novelty":[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1,0,0,0,0],"hop_ms":100,"min_bpm":60,"max_bpm":180}
JSON
```

The strongest candidate is **120 BPM**. Half-time at 60 BPM also fits. The raw sum favors periods with more overlapping samples. Compare the reported means and check accents across several windows before choosing a pulse level. Flat input has no timing evidence.

## Trace a quiet mixer without playing audio

Run `python3 run.py flow levels` for the measurement procedure. For one isolated signal, collect sample peaks in dBFS from the same interval at successive taps. Enter the expected signed gain in dB between each pair of taps.

```sh
python3 run.py lab gain-chain '{"peaks_dbfs":[-3,-9,-9],"expected_db":[0,0],"tolerance_db":0.1}'
python3 run.py lab gain-residual '{"reference":[1,-1],"output":[1,1]}'
```

The first command locates an unexplained 6 dB drop at transition 1. Set `expected_db` to `[-6,0]` and the discrepancy disappears. The second command uses aligned linear samples. Its output has the same RMS as the reference, but a gain change alone cannot account for it. The relative residual is approximately 1. A silent reference is rejected, and silence at the output gives a null residual fraction. These checks cannot establish speaker loudness.

## Look up a book section

The [section map](SECTIONS.md) has 252 numbered entries from the 2015 edition. A **cited** skill names that section as its basis. A **related** route points to a useful procedure based on a different section. A group opens its children. The runner requires no book files.

```sh
python3 run.py section 2.1.1
python3 run.py show phase-delay
python3 run.py lab phase-delay '{"hz":100,"cycles":-0.25,"min_ms":0,"max_ms":15}'
```

The example returns **2.5 and 12.5 ms**. They differ by exactly one cycle at 100 Hz. To tell them apart, check another frequency or an independent attack time from the same signal. Two unrelated tracks can have different bass phases even with aligned beats.

## Choose the job

| Command | What it does |
|---|---|
| `python3 run.py list --chapter 6` | Browse one topic. Omit the chapter to list all 200. |
| `python3 run.py find "relink a moved track"` | Rank up to five procedures using English keywords. Inspect the selected procedure before applying it. |
| `python3 run.py show duplicate-relink` | Read the steps, worked check, failure case, expected output and source location. |
| `python3 run.py section 6.3` | Show cited and related procedures under a numbered section. |
| `python3 run.py flow relink` | Print an ordered checklist and the evidence to collect at each step. |
| `python3 run.py labs` | List executable calculations. The remaining procedures are instructions. |
| `python3 run.py lab fingerprint-offset` | Run a checked example and print its input shape, assumptions and result. |
| `python3 run.py lab pitch-frequency '{"hz":220,"a4_hz":440}'` | Calculate a pitch from supplied measurements. Use `-` for JSON on stdin. |

Available workflows are `levels`, `tempo`, `sync`, `previews`, `relink`, `key`, `crates`, `phrases`, `align`, `chords`, `separate`, `midi` and `identify`. For example, use `relink` to distinguish a moved original from an edit that only shares an intro. Keep the old reference until the verification supports a safe replacement.

## Use with Codex or Claude Code

Keep the checkout in a stable location. The installer creates directory symlinks and checks for conflicts before writing. A new session may be needed to refresh discovery.

```sh
python3 scripts/install.py
python3 scripts/install.py --check
```

The default installs the dispatcher and all procedures into the skills folder under CODEX_HOME or ~/.codex. Pass `--router-only` for just the dispatcher or `--root ~/.claude/skills` for Claude Code. To uninstall, repeat your options with `--remove`. Only links pointing to this checkout are removed.

Example prompts

- `$music-processing Investigate a grid that lines up at the start and drifts after three minutes.`
- `$fmp-waveform-overview Preserve quiet breaks in a 160-column library preview.`
- `$fmp-duplicate-relink Decide whether cues still match after a file was re-encoded.`

The companion [use dispatcher](https://github.com/jpoindexter/use-skill) can route these requests when installed. The command-line runner also works independently.

## Contribute

Each procedure lives in its own folder under [skills](skills). Keep the trigger specific, document units, add an independent counterexample and state what the result cannot establish. Section numbers, starting pages and related routes live in `sections.tsv`. Keep a single primary section in each skill. Remove a related route when a direct citation replaces it. Regenerate both indexes with the catalog command below. Numerical labs use small input dictionaries and expected outputs. Add a focused check, then run the following checks.

```sh
python3 scripts/catalog.py
python3 scripts/check.py
```

Use original examples. Do not submit book text, scans, proprietary recordings or personal library exports. Include only data you can share. Report the command, expected result and actual result for a bug.
