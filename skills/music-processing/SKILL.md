---
name: music-processing
description: Route music information retrieval and DJ analysis tasks across questions about numbered sections of Müller’s Fundamentals of Music Processing, pitch, MIDI, waveform previews, spectra, synchronization, beat tracking, chord or key estimates, song structure, fingerprinting, library matches and source separation. Use to choose or chain fmp procedures and run offline numeric examples.
---

# Music processing runner

Resolve this skill's real folder through any symlink. Run `python3 scripts/run.py` from that folder in an intact checkout. The runner reads sibling skills. Python 3.10+ is sufficient.

1. Identify the decision and evidence available. Distinguish notation, feature arrays, sample positions, observed playback time and the rendered display. Establish units, source rate, clock origin and any playback ratio before comparing measurements.
2. Use `find "task in plain English"` to rank procedures. For a numbered section of the 2015 edition use `section NUMBER`. Treat related hits as suggestions and cite the actual basis from `show ID`. For a multi-step task use `flow NAME` as an ordered checklist. Select only steps relevant to the supplied evidence. Read each selected skill via `show ID`, then apply it to the user's case.
3. Use `labs` for available calculators. Run `lab ID` to see the checked example and input schema. Supply a JSON object as a second argument, or `-` for stdin, for actual measurements. The example is synthetic. A workflow listing alone performs no analysis.
4. Compare the result with the procedure's independent check and a plausible alternative. Report the evidence, units, interpretation and smallest unresolved check. Preserve local files, playback and hardware settings unless the task explicitly authorizes a change.

| Job | Flow |
|---|---|
| Quiet output or a suspected gain change | levels |
| Unknown BPM or ambiguous pulse level | tempo |
| Beat timing and bar phase against a reference | sync |
| Compact track and library displays | previews |
| Locate moved recordings or confirm an excerpt | relink or identify |
| Estimate tonal center or decode a chord sequence | key or chords |
| Suggest library candidates or section markers | crates or phrases |
| Map corresponding positions across performances | align |
| Compare harmonic and percussive components | separate |
| Check a symbolic import | midi |

For a level mismatch use `lab gain-chain` on dBFS readings from consecutive taps. With time-aligned linear samples use `lab gain-residual` to test the gain-only explanation. Digital measurements cannot establish loudness at the speakers.

Use `lab autocorrelation-tempogram` to rank candidate periods from onset strengths. Use `timing` when you have a tempo prior and reference timestamps.

For phase measurements of the same component use `lab phase-delay` to list compatible delays within the supplied bounds. Never set a beat offset from a single component.

For two already playing decks, compare output onsets and displayed beats independently. If installed, `dj-beat-alignment` can check paired observations. For an audio-thread stall or static level loss use the corresponding audio engineering diagnostic instead. This collection neither plays audio nor establishes device or listening acceptance.
