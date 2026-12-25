# Find a procedure by section

Numbers follow the 2015 edition. Page numbers refer to the supplied PDF viewer. A cited procedure names this section as its basis. A related procedure applies nearby ideas and cites a different section. A group leads to more specific entries below it.

Try `python3 run.py section 2.1.1` for a branch or `python3 run.py section 2.1.1.1` for a single entry. [Browse by task](CATALOG.md) · [Audit notes](COVERAGE.md)

## 1. Events, pitch and waveforms

| Section | Starts on PDF page | Route | Procedure |
|---|---:|---|---|
| 1 | 27 | Cited | [Estimate pitch from cycle spacing](skills/fmp-period-from-wave/SKILL.md) · [Separate acoustic delay from transport timing](skills/fmp-propagation-delay/SKILL.md) · [Compare equal octave divisions](skills/fmp-tuning-division/SKILL.md) |
| 1.1 | 28 | Group | See 1.1.1, 1.1.2 |
| 1.1.1 | 29 | Cited | [Preserve pitch spelling](skills/fmp-pitch-spelling/SKILL.md) |
| 1.1.2 | 31 | Cited | [Map meter and pickups](skills/fmp-meter-map/SKILL.md) · [Translate a tempo marking into elapsed time](skills/fmp-pulse-unit/SKILL.md) |
| 1.2 | 36 | Group | See 1.2.1, 1.2.2, 1.2.3, 1.2.4 |
| 1.2.1 | 37 | Cited | [Rasterize event intervals](skills/fmp-piano-roll/SKILL.md) |
| 1.2.2 | 39 | Cited | [Convert MIDI ticks to elapsed time](skills/fmp-midi-clock/SKILL.md) · [Pair MIDI events](skills/fmp-midi-events/SKILL.md) |
| 1.2.3 | 41 | Cited | [Check score interchange](skills/fmp-score-roundtrip/SKILL.md) |
| 1.2.4 | 43 | Cited | [Audit optical score recognition](skills/fmp-omr-review/SKILL.md) |
| 1.3 | 44 | Group | See 1.3.1, 1.3.2, 1.3.3, 1.3.4 |
| 1.3.1 | 45 | Cited | [Reduce a waveform to preview columns](skills/fmp-waveform-overview/SKILL.md) |
| 1.3.2 | 47 | Cited | [Estimate pitch and tuning error](skills/fmp-pitch-frequency/SKILL.md) |
| 1.3.3 | 50 | Cited | [Locate a level drop in a mixer](skills/fmp-gain-chain/SKILL.md) · [Choose a level measurement](skills/fmp-level-units/SKILL.md) |
| 1.3.4 | 52 | Cited | [Separate tremolo from vibrato](skills/fmp-modulation-type/SKILL.md) · [Compare timbre over time](skills/fmp-timbre-profile/SKILL.md) |
| 1.4 | 56 | Cited | [Choose a music representation](skills/fmp-representation/SKILL.md) |

## 2. Sampling and spectra

| Section | Starts on PDF page | Route | Procedure |
|---|---:|---|---|
| 2 | 64 | Cited | [Budget short-time transform calls](skills/fmp-fft-workload/SKILL.md) · [Distinguish acoustic beating from beat drift](skills/fmp-interference/SKILL.md) · [Detect nonlinear gain staging](skills/fmp-quantizer-linearity/SKILL.md) · [Investigate spectrogram edge stripes](skills/fmp-stft-edge-artifacts/SKILL.md) |
| 2.1 | 65 | Group | See 2.1.1, 2.1.2, 2.1.3, 2.1.4 |
| 2.1.1 | 67 | Cited | [Check a single frequency](skills/fmp-fourier-probe/SKILL.md) |
| 2.1.1.1 | 67 | Cited | [Find the possible delays behind one phase reading](skills/fmp-phase-delay/SKILL.md) |
| 2.1.1.2 | 68 | Related | [Compare integrated evidence across sample rates](skills/fmp-sample-integral/SKILL.md) (cites §2.3.4.2) |
| 2.1.1.3 | 69 | Related | [Check a single frequency](skills/fmp-fourier-probe/SKILL.md) (cites §2.1.1) |
| 2.1.1.4 | 70 | Related | [Interpret complex spectrum phase](skills/fmp-complex-phase/SKILL.md) (cites §2.3.2.2) |
| 2.1.1.5 | 71 | Related | [Check a single frequency](skills/fmp-fourier-probe/SKILL.md) (cites §2.1.1) |
| 2.1.1.6 | 72 | Related | [Verify a DFT implementation](skills/fmp-dft-roundtrip/SKILL.md) (cites §2.4.2) |
| 2.1.2 | 73 | Related | [Compare timbre over time](skills/fmp-timbre-profile/SKILL.md) (cites §1.3.4) |
| 2.1.3 | 74 | Related | [Verify a DFT implementation](skills/fmp-dft-roundtrip/SKILL.md) (cites §2.4.2) |
| 2.1.4 | 78 | Cited | [Select a Fourier analysis domain](skills/fmp-analysis-domain/SKILL.md) |
| 2.2 | 82 | Group | See 2.2.1, 2.2.2, 2.2.3 |
| 2.2.1 | 83 | Cited | [Diagnose cancellation in a downmix](skills/fmp-mono-fold/SKILL.md) |
| 2.2.2 | 85 | Group | See 2.2.2.1, 2.2.2.2 |
| 2.2.2.1 | 85 | Cited | [Define a signal clock](skills/fmp-signal-clock/SKILL.md) |
| 2.2.2.2 | 86 | Cited | [Check amplitude quantization](skills/fmp-quantize/SKILL.md) |
| 2.2.3 | 88 | Group | See 2.2.3.1, 2.2.3.2, 2.2.3.3, 2.2.3.4, 2.2.3.5, 2.2.3.6, 2.2.3.7 |
| 2.2.3.1 | 88 | Related | [Interpret complex spectrum phase](skills/fmp-complex-phase/SKILL.md) (cites §2.3.2.2) |
| 2.2.3.2 | 88 | Related | [Measure signal similarity](skills/fmp-signal-projection/SKILL.md) (cites §2.2.3.3) |
| 2.2.3.3 | 89 | Cited | [Check whether two signals differ only by gain](skills/fmp-gain-residual/SKILL.md) · [Measure signal similarity](skills/fmp-signal-projection/SKILL.md) |
| 2.2.3.4 | 90 | Cited | [Compare energy across unequal excerpts](skills/fmp-energy-duration/SKILL.md) |
| 2.2.3.5 | 91 | Related | [Compare integrated evidence across sample rates](skills/fmp-sample-integral/SKILL.md) (cites §2.3.4.2) |
| 2.2.3.6 | 92 | Related | [Inspect periodic components](skills/fmp-harmonic-series/SKILL.md) (cites §2.3.2.4) |
| 2.2.3.7 | 93 | Related | [Measure signal similarity](skills/fmp-signal-projection/SKILL.md) (cites §2.2.3.3) |
| 2.3 | 94 | Group | See 2.3.1, 2.3.2, 2.3.3, 2.3.4 |
| 2.3.1 | 94 | Related | [Inspect periodic components](skills/fmp-harmonic-series/SKILL.md) (cites §2.3.2.4) |
| 2.3.2 | 96 | Group | See 2.3.2.1, 2.3.2.2, 2.3.2.3, 2.3.2.4 |
| 2.3.2.1 | 97 | Related | [Interpret complex spectrum phase](skills/fmp-complex-phase/SKILL.md) (cites §2.3.2.2) |
| 2.3.2.2 | 98 | Cited | [Interpret complex spectrum phase](skills/fmp-complex-phase/SKILL.md) |
| 2.3.2.3 | 99 | Related | [Inspect periodic components](skills/fmp-harmonic-series/SKILL.md) (cites §2.3.2.4) |
| 2.3.2.4 | 100 | Cited | [Inspect periodic components](skills/fmp-harmonic-series/SKILL.md) |
| 2.3.3 | 102 | Group | See 2.3.3.1, 2.3.3.2, 2.3.3.3 |
| 2.3.3.1 | 103 | Cited | [Predict cancellation between coherent components](skills/fmp-phasor-sum/SKILL.md) |
| 2.3.3.2 | 104 | Cited | [Check transient spectral coverage](skills/fmp-impulse-response/SKILL.md) |
| 2.3.3.3 | 105 | Cited | [Separate delay from frequency translation](skills/fmp-spectral-shifts/SKILL.md) |
| 2.3.4 | 107 | Group | See 2.3.4.1, 2.3.4.2, 2.3.4.3 |
| 2.3.4.1 | 107 | Cited | [Find spectral folding](skills/fmp-alias-risk/SKILL.md) |
| 2.3.4.2 | 108 | Cited | [Compare integrated evidence across sample rates](skills/fmp-sample-integral/SKILL.md) |
| 2.3.4.3 | 110 | Cited | [Check a moving frequency ridge](skills/fmp-chirp-check/SKILL.md) |
| 2.4 | 111 | Group | See 2.4.1, 2.4.2, 2.4.3, 2.4.4 |
| 2.4.1 | 111 | Cited | [Handle finite signal boundaries](skills/fmp-frame-boundaries/SKILL.md) |
| 2.4.2 | 113 | Cited | [Verify a DFT implementation](skills/fmp-dft-roundtrip/SKILL.md) |
| 2.4.3 | 114 | Cited | [Check FFT stages](skills/fmp-fft-split/SKILL.md) |
| 2.4.4 | 117 | Cited | [Calibrate FFT bins](skills/fmp-bin-map/SKILL.md) · [Recover time-domain energy from a real half spectrum](skills/fmp-spectrum-energy/SKILL.md) |
| 2.5 | 118 | Group | See 2.5.1, 2.5.2, 2.5.3 |
| 2.5.1 | 119 | Group | See 2.5.1.1, 2.5.1.2 |
| 2.5.1.1 | 120 | Cited | [Reconcile STFT phase origins](skills/fmp-stft-phase/SKILL.md) |
| 2.5.1.2 | 122 | Cited | [Diagnose spectral leakage](skills/fmp-spectral-leakage/SKILL.md) |
| 2.5.2 | 123 | Cited | [Choose spectrogram resolution](skills/fmp-spectrogram-scale/SKILL.md) |
| 2.5.3 | 127 | Group | See 2.5.3.1, 2.5.3.2 |
| 2.5.3.1 | 128 | Cited | [Count analysis frames and expose missing tails](skills/fmp-frame-coverage/SKILL.md) · [Align STFT frames to playback](skills/fmp-stft-clock/SKILL.md) |
| 2.5.3.2 | 129 | Cited | [Isolate the cause of a changed spectrogram](skills/fmp-stft-comparison/SKILL.md) |
| 2.6 | 130 | Related | [Select a Fourier analysis domain](skills/fmp-analysis-domain/SKILL.md) (cites §2.1.4) |

## 3. Alignment and synchronization

| Section | Starts on PDF page | Route | Procedure |
|---|---:|---|---|
| 3 | 140 | Cited | [Count equally optimal DTW alignments](skills/fmp-count-dtw-ties/SKILL.md) · [Audit metric assumptions in DTW search](skills/fmp-dtw-metric-audit/SKILL.md) · [Measure edit distance between symbolic event lists](skills/fmp-edit-distance/SKILL.md) · [Choose FFT length for pitch bin resolution](skills/fmp-pitch-bin-resolution/SKILL.md) · [Tile a cosine cost matrix for alignment](skills/fmp-tile-cosine-cost/SKILL.md) |
| 3.1 | 142 | Group | See 3.1.1, 3.1.2 |
| 3.1.1 | 143 | Cited | [Pool spectral power into pitch bands](skills/fmp-pool-pitch-bands/SKILL.md) |
| 3.1.2 | 148 | Cited | [Fold pitch energy across octaves](skills/fmp-fold-chroma/SKILL.md) |
| 3.1.2.1 | 150 | Cited | [Correct fractional tuning offsets](skills/fmp-calibrate-tuning/SKILL.md) · [Control chroma dynamic range](skills/fmp-condition-chroma/SKILL.md) |
| 3.1.2.2 | 153 | Cited | [Align a global transposition](skills/fmp-rotate-chroma/SKILL.md) |
| 3.1.2.3 | 154 | Cited | [Select chroma features across recording conditions](skills/fmp-chroma-variant/SKILL.md) |
| 3.2 | 156 | Group | See 3.2.1, 3.2.2 |
| 3.2.1 | 156 | Cited | [Select frame costs for synchronization](skills/fmp-build-alignment-cost/SKILL.md) |
| 3.2.1.1 | 159 | Cited | [Validate an imported DTW path](skills/fmp-validate-dtw-path/SKILL.md) |
| 3.2.1.2 | 160 | Related | [Recover a full dynamic time warping path](skills/fmp-global-dtw/SKILL.md) (cites §3.2.1.3) |
| 3.2.1.3 | 162 | Cited | [Recover a full dynamic time warping path](skills/fmp-global-dtw/SKILL.md) |
| 3.2.2 | 166 | Group | See 3.2.2.1, 3.2.2.2, 3.2.2.3, 3.2.2.4 |
| 3.2.2.1 | 166 | Cited | [Charge intermediate cells in compound DTW steps](skills/fmp-compound-dtw-steps/SKILL.md) · [Control local stretching in DTW](skills/fmp-constrain-dtw-steps/SKILL.md) |
| 3.2.2.2 | 167 | Cited | [Calibrate diagonal bias in weighted DTW](skills/fmp-dtw-weight-bias/SKILL.md) |
| 3.2.2.3 | 168 | Cited | [Bound a global alignment corridor](skills/fmp-band-dtw/SKILL.md) |
| 3.2.2.4 | 169 | Cited | [Refine coarse alignments at full resolution](skills/fmp-multiscale-dtw/SKILL.md) |
| 3.3 | 171 | Group | See 3.3.1, 3.3.2 |
| 3.3.1 | 171 | Group | See 3.3.1.1, 3.3.1.2 |
| 3.3.1.1 | 172 | Cited | [Transfer a playhead between performances](skills/fmp-transfer-playhead/SKILL.md) |
| 3.3.1.2 | 174 | Cited | [Link score regions to performance time](skills/fmp-map-score-regions/SKILL.md) |
| 3.3.2 | 176 | Cited | [Derive tempo from aligned beat positions](skills/fmp-aligned-tempo/SKILL.md) |
| 3.4 | 179 | Group | See 3.4.1, 3.4.2, 3.4.3, 3.4.4 |
| 3.4.1 | 179 | Cited | [Keep octave bands on a shared time grid](skills/fmp-octave-clock/SKILL.md) |
| 3.4.2 | 181 | Cited | [Prune DTW candidates using a lower bound](skills/fmp-dtw-lower-bound/SKILL.md) · [Recover shared events with a longest common subsequence](skills/fmp-shared-event-order/SKILL.md) |
| 3.4.3 | 181 | Cited | [Resolve jumps in score alignment](skills/fmp-repeat-navigation/SKILL.md) · [Stress-test causal score following](skills/fmp-test-score-following/SKILL.md) |
| 3.4.4 | 183 | Cited | [Compare expressive timing after removing overall speed](skills/fmp-tempo-profile/SKILL.md) |

## 4. Sections and repeats

| Section | Starts on PDF page | Route | Procedure |
|---|---:|---|---|
| 4 | 192 | Cited | [Estimate the work of an exhaustive fitness scape plot](skills/fmp-estimate-scape-work/SKILL.md) · [Filter excerpt candidates by anchor and exclusion regions](skills/fmp-scape-region-mask/SKILL.md) · [Handle gaps in section labels before scoring](skills/fmp-section-label-gaps/SKILL.md) · [Choose a logarithmic grid of tempo ratios](skills/fmp-tempo-slope-grid/SKILL.md) |
| 4.1 | 194 | Group | See 4.1.1, 4.1.2, 4.1.3 |
| 4.1.1 | 195 | Cited | [Separate phrases from larger sections](skills/fmp-section-hierarchy/SKILL.md) |
| 4.1.2 | 197 | Related | [Separate phrases from larger sections](skills/fmp-section-hierarchy/SKILL.md) (cites §4.1.1) |
| 4.1.3 | 200 | Cited | [Choose evidence for structural segmentation](skills/fmp-choose-structure-features/SKILL.md) |
| 4.2 | 203 | Group | See 4.2.1, 4.2.2 |
| 4.2.1 | 203 | Cited | [Distinguish repetition paths from uniform blocks](skills/fmp-read-self-similarity/SKILL.md) |
| 4.2.2 | 209 | Group | See 4.2.2.1, 4.2.2.2, 4.2.2.3, 4.2.2.4 |
| 4.2.2.1 | 209 | Cited | [Set a frame budget for self-similarity analysis](skills/fmp-ssm-frame-budget/SKILL.md) |
| 4.2.2.2 | 211 | Cited | [Connect fragmented repetition paths](skills/fmp-smooth-ssm-paths/SKILL.md) |
| 4.2.2.3 | 215 | Cited | [Find repeats across local key changes](skills/fmp-find-transposed-repeats/SKILL.md) |
| 4.2.2.4 | 217 | Cited | [Suppress weak similarity links](skills/fmp-threshold-ssm/SKILL.md) |
| 4.3 | 220 | Group | See 4.3.1, 4.3.2, 4.3.3 |
| 4.3.1 | 220 | Group | See 4.3.1.1, 4.3.1.2, 4.3.1.3, 4.3.1.4 |
| 4.3.1.1 | 222 | Related | [Recover nonoverlapping repeat occurrences](skills/fmp-match-repeat-family/SKILL.md) (cites §4.3.1.2) |
| 4.3.1.2 | 223 | Cited | [Recover nonoverlapping repeat occurrences](skills/fmp-match-repeat-family/SKILL.md) |
| 4.3.1.3 | 225 | Cited | [Rank excerpts by repetition and coverage](skills/fmp-score-thumbnail/SKILL.md) |
| 4.3.1.4 | 227 | Related | [Rank excerpts by repetition and coverage](skills/fmp-score-thumbnail/SKILL.md) (cites §4.3.1.3) |
| 4.3.2 | 227 | Cited | [Inspect repetition across excerpt lengths](skills/fmp-build-fitness-scape/SKILL.md) |
| 4.3.3 | 228 | Cited | [Choose a representative repeat](skills/fmp-chorus-candidates/SKILL.md) |
| 4.4 | 232 | Group | See 4.4.1, 4.4.2 |
| 4.4.1 | 233 | Cited | [Detect transitions between uniform sections](skills/fmp-checkerboard-novelty/SKILL.md) |
| 4.4.2 | 237 | Cited | [Detect changes in repeat relationships](skills/fmp-lag-novelty/SKILL.md) |
| 4.5 | 240 | Group | See 4.5.1, 4.5.2, 4.5.3, 4.5.4, 4.5.5 |
| 4.5.1 | 241 | Cited | [Select detection metrics](skills/fmp-metric-audit/SKILL.md) |
| 4.5.2 | 242 | Related | [Compare section groups despite renamed labels](skills/fmp-evaluate-section-labels/SKILL.md) (cites §4.5.3) |
| 4.5.3 | 243 | Cited | [Compare section groups despite renamed labels](skills/fmp-evaluate-section-labels/SKILL.md) |
| 4.5.4 | 245 | Cited | [Score boundaries without duplicate credit](skills/fmp-evaluate-boundaries/SKILL.md) |
| 4.5.5 | 246 | Cited | [Evaluate a representative excerpt against alternatives](skills/fmp-evaluate-thumbnail/SKILL.md) |
| 4.6 | 249 | Group | See 4.6.1, 4.6.2, 4.6.3, 4.6.4 |
| 4.6.1 | 250 | Related | [Distinguish repetition paths from uniform blocks](skills/fmp-read-self-similarity/SKILL.md) (cites §4.2.1) |
| 4.6.2 | 251 | Related | [Choose a representative repeat](skills/fmp-chorus-candidates/SKILL.md) (cites §4.3.3) |
| 4.6.3 | 252 | Cited | [Select boundaries by within-section consistency](skills/fmp-homogeneous-blocks/SKILL.md) |
| 4.6.4 | 253 | Cited | [Measure disagreement among structure annotations](skills/fmp-audit-structure-references/SKILL.md) |

## 5. Harmony and chord models

| Section | Starts on PDF page | Route | Procedure |
|---|---:|---|---|
| 5 | 262 | Cited | [Calibrate chord dwell time](skills/fmp-chord-dwell/SKILL.md) · [Audit interval complements across tunings](skills/fmp-interval-complement/SKILL.md) |
| 5.1 | 264 | Group | See 5.1.1, 5.1.2 |
| 5.1.1 | 264 | Group | See 5.1.1.1, 5.1.1.2, 5.1.1.3 |
| 5.1.1.1 | 265 | Related | [Preserve pitch spelling](skills/fmp-pitch-spelling/SKILL.md) (cites §1.1.1) |
| 5.1.1.2 | 266 | Cited | [Check partial alignment](skills/fmp-interval-coincidence/SKILL.md) |
| 5.1.1.3 | 267 | Related | [Check partial alignment](skills/fmp-interval-coincidence/SKILL.md) (cites §5.1.1.2) |
| 5.1.2 | 268 | Group | See 5.1.2.1, 5.1.2.2, 5.1.2.3, 5.1.2.4, 5.1.2.5, 5.1.2.6 |
| 5.1.2.1 | 268 | Cited | [Test altered triads for root ambiguity](skills/fmp-triad-quality/SKILL.md) |
| 5.1.2.2 | 270 | Cited | [Identify a triad inversion](skills/fmp-chord-inversion/SKILL.md) |
| 5.1.2.3 | 271 | Cited | [Test for a raised seventh in a minor region](skills/fmp-minor-variant/SKILL.md) |
| 5.1.2.4 | 273 | Cited | [Compare key signatures for harmonic mixing](skills/fmp-fifths-distance/SKILL.md) |
| 5.1.2.5 | 275 | Cited | [Compare plausible keys](skills/fmp-key-context/SKILL.md) |
| 5.1.2.6 | 277 | Cited | [Compare harmonic motion across transpositions](skills/fmp-relative-progression/SKILL.md) |
| 5.2 | 278 | Group | See 5.2.1, 5.2.2, 5.2.3, 5.2.4 |
| 5.2.1 | 279 | Cited | [Score triads from chroma](skills/fmp-chord-templates/SKILL.md) |
| 5.2.2 | 282 | Group | See 5.2.2.1, 5.2.2.2 |
| 5.2.2.1 | 283 | Cited | [Locate disagreements between chord annotators](skills/fmp-chord-reference-dispute/SKILL.md) |
| 5.2.2.2 | 284 | Cited | [Grade chord annotations](skills/fmp-chord-evaluation/SKILL.md) |
| 5.2.3 | 285 | Cited | [Explain competing chord labels](skills/fmp-chord-ambiguity/SKILL.md) |
| 5.2.3.1 | 285 | Related | [Explain competing chord labels](skills/fmp-chord-ambiguity/SKILL.md) (cites §5.2.3) |
| 5.2.3.2 | 286 | Related | [Explain competing chord labels](skills/fmp-chord-ambiguity/SKILL.md) (cites §5.2.3) |
| 5.2.3.3 | 287 | Cited | [Correct a chord tuning offset](skills/fmp-chord-tuning/SKILL.md) |
| 5.2.3.4 | 289 | Related | [Explain competing chord labels](skills/fmp-chord-ambiguity/SKILL.md) (cites §5.2.3) |
| 5.2.4 | 291 | Group | See 5.2.4.1, 5.2.4.2, 5.2.4.3, 5.2.4.4 |
| 5.2.4.1 | 291 | Cited | [Model overtones in chord masks](skills/fmp-harmonic-chord-model/SKILL.md) |
| 5.2.4.2 | 292 | Cited | [Learn transposed chord prototypes](skills/fmp-learn-chord-prototypes/SKILL.md) |
| 5.2.4.3 | 294 | Cited | [Select compression for a chord recognizer](skills/fmp-chord-compression-sweep/SKILL.md) |
| 5.2.4.4 | 296 | Cited | [Tune chord feature smoothing](skills/fmp-chord-prefilter/SKILL.md) |
| 5.3 | 298 | Group | See 5.3.1, 5.3.2, 5.3.3, 5.3.4 |
| 5.3.1 | 298 | Cited | [Score a proposed state sequence](skills/fmp-markov-path/SKILL.md) |
| 5.3.2 | 301 | Related | [Compute observation likelihood](skills/fmp-hmm-evidence/SKILL.md) (cites §5.3.3.1) |
| 5.3.3 | 304 | Group | See 5.3.3.1, 5.3.3.2, 5.3.3.3 |
| 5.3.3.1 | 304 | Cited | [Compute observation likelihood](skills/fmp-hmm-evidence/SKILL.md) |
| 5.3.3.2 | 305 | Cited | [Decode a chord path](skills/fmp-viterbi-chords/SKILL.md) |
| 5.3.3.3 | 310 | Cited | [Reestimate hidden state parameters](skills/fmp-hmm-reestimate/SKILL.md) · [Check local confidence in decoded chords](skills/fmp-hmm-state-confidence/SKILL.md) |
| 5.3.4 | 312 | Group | See 5.3.4.1, 5.3.4.2, 5.3.4.3 |
| 5.3.4.1 | 312 | Cited | [Choose chord emission models](skills/fmp-chord-emissions/SKILL.md) |
| 5.3.4.2 | 313 | Cited | [Isolate chord persistence](skills/fmp-chord-transitions/SKILL.md) |
| 5.3.4.3 | 315 | Cited | [Measure whether two smoothing stages compete](skills/fmp-chord-smoothing-interaction/SKILL.md) |
| 5.4 | 318 | Related | [Grade chord annotations](skills/fmp-chord-evaluation/SKILL.md) (cites §5.2.2.2) |

## 6. Onsets, tempo and beat tracking

| Section | Starts on PDF page | Route | Procedure |
|---|---:|---|---|
| 6 | 327 | Cited | [Verify lag calculations before tempo tracking](skills/fmp-autocorrelation-audit/SKILL.md) · [Verify beat scores by exhaustive search](skills/fmp-beat-score-audit/SKILL.md) · [Bound beat predecessor search](skills/fmp-beat-search-band/SKILL.md) · [Update rectangular energy in constant time](skills/fmp-rolling-energy/SKILL.md) · [Measure lag collisions on a tempo grid](skills/fmp-tempo-resolution/SKILL.md) |
| 6.1 | 329 | Group | See 6.1.1, 6.1.2, 6.1.3, 6.1.4 |
| 6.1.1 | 330 | Cited | [Detect attacks from energy](skills/fmp-energy-onsets/SKILL.md) |
| 6.1.2 | 333 | Cited | [Expose masked attacks with flux](skills/fmp-spectral-onsets/SKILL.md) |
| 6.1.3 | 337 | Cited | [Detect phase instability](skills/fmp-phase-onsets/SKILL.md) |
| 6.1.4 | 339 | Cited | [Separate attacks from spectral changes](skills/fmp-complex-onsets/SKILL.md) |
| 6.2 | 340 | Group | See 6.2.1, 6.2.2, 6.2.3, 6.2.4 |
| 6.2.1 | 341 | Cited | [Disambiguate tempo levels](skills/fmp-pulse-levels/SKILL.md) |
| 6.2.2 | 343 | Cited | [Measure periodicity with Fourier analysis](skills/fmp-fourier-tempogram/SKILL.md) |
| 6.2.3 | 345 | Cited | [Estimate periodicity from lags](skills/fmp-autocorrelation-tempogram/SKILL.md) · [Reconcile competing tempo estimates](skills/fmp-tempo-trajectory/SKILL.md) |
| 6.2.4 | 349 | Cited | [Fold tempo octaves](skills/fmp-cyclic-tempogram/SKILL.md) |
| 6.3 | 352 | Group | See 6.3.1, 6.3.2, 6.3.3 |
| 6.3.1 | 353 | Group | See 6.3.1.1, 6.3.1.2 |
| 6.3.1.1 | 353 | Cited | [Recover a predominant local pulse](skills/fmp-local-pulse/SKILL.md) |
| 6.3.1.2 | 355 | Cited | [Separate weak pulse agreement from sparse coverage](skills/fmp-pulse-support/SKILL.md) |
| 6.3.2 | 357 | Cited | [Track beats by dynamic programming](skills/fmp-beat-path/SKILL.md) |
| 6.3.3 | 362 | Cited | [Align features to event boundaries](skills/fmp-adaptive-windows/SKILL.md) |
| 6.4 | 365 | Group | See 6.4.1, 6.4.2, 6.4.3 |
| 6.4.1 | 367 | Cited | [Combine complementary onset detectors](skills/fmp-onset-fusion/SKILL.md) · [Convert novelty into event times](skills/fmp-pick-onsets/SKILL.md) |
| 6.4.2 | 367 | Cited | [Diagnose beat grid errors](skills/fmp-beat-grid-audit/SKILL.md) · [Score tempo and phase with a pulse comb](skills/fmp-comb-tempo/SKILL.md) |
| 6.4.3 | 369 | Cited | [Choose a downbeat phase](skills/fmp-downbeat-phase/SKILL.md) |

## 7. Recording search and library identity

| Section | Starts on PDF page | Route | Procedure |
|---|---:|---|---|
| 7 | 378 | Cited | [Budget fingerprint fan-out from peak survival](skills/fmp-landmark-survival/SKILL.md) · [Pair sparse events with a monotone partial match](skills/fmp-partial-match/SKILL.md) · [Recover start costs by reversing subsequence DTW](skills/fmp-reverse-dtw/SKILL.md) · [Prevent matches across recording boundaries](skills/fmp-search-boundaries/SKILL.md) |
| 7.1 | 380 | Group | See 7.1.1, 7.1.2, 7.1.3, 7.1.4 |
| 7.1.1 | 381 | Cited | [Verify duplicate and relink candidates](skills/fmp-duplicate-relink/SKILL.md) · [Calibrate recording identification](skills/fmp-fingerprint-calibration/SKILL.md) |
| 7.1.2 | 383 | Group | See 7.1.2.1, 7.1.2.2 |
| 7.1.2.1 | 383 | Cited | [Extract stable spectral landmarks](skills/fmp-spectral-fingerprints/SKILL.md) |
| 7.1.2.2 | 385 | Cited | [Locate an excerpt by peak overlap](skills/fmp-fingerprint-offset/SKILL.md) |
| 7.1.3 | 387 | Cited | [Index fingerprints and accumulate offset votes](skills/fmp-fingerprint-index/SKILL.md) |
| 7.1.4 | 390 | Cited | [Pair spectral landmarks for selective lookup](skills/fmp-landmark-pairs/SKILL.md) |
| 7.2 | 394 | Group | See 7.2.1, 7.2.2, 7.2.3 |
| 7.2.1 | 394 | Cited | [Smooth chroma for performance search](skills/fmp-cens-features/SKILL.md) |
| 7.2.2 | 399 | Cited | [Find repeated excerpts at a fixed tempo](skills/fmp-diagonal-search/SKILL.md) |
| 7.2.3 | 402 | Cited | [Locate a tempo-varying excerpt](skills/fmp-subsequence-dtw/SKILL.md) · [Search across unknown key shifts](skills/fmp-transposed-search/SKILL.md) |
| 7.3 | 407 | Group | See 7.3.1, 7.3.2, 7.3.3 |
| 7.3.1 | 408 | Cited | [Define what counts as the same song](skills/fmp-version-policy/SKILL.md) |
| 7.3.1.1 | 408 | Related | [Define what counts as the same song](skills/fmp-version-policy/SKILL.md) (cites §7.3.1) |
| 7.3.1.2 | 410 | Cited | [Choose tolerances for version search](skills/fmp-version-invariance/SKILL.md) |
| 7.3.2 | 412 | Cited | [Rank alternate versions by shared passages](skills/fmp-version-alignment/SKILL.md) |
| 7.3.3 | 417 | Cited | [Measure retrieval sensitivity to ties](skills/fmp-ranking-ties/SKILL.md) · [Evaluate ranked music retrieval](skills/fmp-retrieval-evaluation/SKILL.md) |
| 7.4 | 422 | Group | See 7.4.1, 7.4.2, 7.4.3, 7.4.4, 7.4.5 |
| 7.4.1 | 423 | Cited | [Reconcile song metadata across releases](skills/fmp-metadata-consensus/SKILL.md) |
| 7.4.2 | 425 | Cited | [Shortlist recordings with chroma shingles](skills/fmp-shingle-search/SKILL.md) |
| 7.4.3 | 427 | Cited | [Compare excerpt sampling for version retrieval](skills/fmp-version-sampling/SKILL.md) |
| 7.4.4 | 428 | Cited | [Choose audio alignment boundaries](skills/fmp-alignment-boundaries/SKILL.md) |
| 7.4.5 | 430 | Cited | [Rank candidates for a smart crate](skills/fmp-crate-retrieval/SKILL.md) |

## 8. Source separation and melody

| Section | Starts on PDF page | Route | Procedure |
|---|---:|---|---|
| 8 | 437 | Cited | [Audit harmonic rounding on a log pitch grid](skills/fmp-harmonic-rounding/SKILL.md) · [Reserve ambiguous spectral bins for a residual](skills/fmp-hpss-residual/SKILL.md) · [Size directional median filters in physical units](skills/fmp-median-span/SKILL.md) · [Test whether an exact factorization identifies sources](skills/fmp-nmf-ambiguity/SKILL.md) · [Decouple phase measurement from frame spacing](skills/fmp-phase-lag/SKILL.md) |
| 8.1 | 439 | Cited | [Choose a separation objective](skills/fmp-separation-target/SKILL.md) |
| 8.1.1 | 442 | Group | See 8.1.1.1, 8.1.1.2 |
| 8.1.1.1 | 442 | Cited | [Estimate sustained and transient energy](skills/fmp-hpss-medians/SKILL.md) |
| 8.1.1.2 | 445 | Cited | [Partition harmonic and percussive bins](skills/fmp-hpss-masks/SKILL.md) |
| 8.1.2 | 447 | Group | See 8.1.2.1, 8.1.2.2 |
| 8.1.2.1 | 447 | Cited | [Check overlap weights before inverse transforms](skills/fmp-window-overlap/SKILL.md) |
| 8.1.2.2 | 449 | Cited | [Audit masked spectral reconstruction](skills/fmp-masked-reconstruction/SKILL.md) |
| 8.1.3 | 451 | Cited | [Test separation before feature extraction](skills/fmp-hpss-feature-test/SKILL.md) |
| 8.2 | 453 | Group | See 8.2.1, 8.2.2, 8.2.3 |
| 8.2.1 | 456 | Cited | [Refine bin frequencies from phase](skills/fmp-phase-frequency/SKILL.md) |
| 8.2.2 | 461 | Group | See 8.2.2.1, 8.2.2.2, 8.2.2.3 |
| 8.2.2.1 | 461 | Related | [Accumulate harmonic evidence on a pitch grid](skills/fmp-harmonic-salience/SKILL.md) (cites §8.2.2.3) |
| 8.2.2.2 | 463 | Cited | [Check pitch reassignment for lost energy](skills/fmp-pitch-reassignment/SKILL.md) |
| 8.2.2.3 | 464 | Cited | [Accumulate harmonic evidence on a pitch grid](skills/fmp-harmonic-salience/SKILL.md) |
| 8.2.3 | 466 | Group | See 8.2.3.1, 8.2.3.2, 8.2.3.3 |
| 8.2.3.1 | 466 | Cited | [Track a continuous predominant frequency](skills/fmp-melody-contour/SKILL.md) |
| 8.2.3.2 | 468 | Cited | [Constrain melody tracking with aligned events](skills/fmp-score-f0-regions/SKILL.md) |
| 8.2.3.3 | 470 | Cited | [Separate a tracked melodic voice](skills/fmp-melody-mask/SKILL.md) |
| 8.3 | 472 | Group | See 8.3.1, 8.3.2, 8.3.3 |
| 8.3.1 | 474 | Group | See 8.3.1.1, 8.3.1.2, 8.3.1.3, 8.3.1.4 |
| 8.3.1.1 | 475 | Cited | [Budget dense factor storage before choosing rank](skills/fmp-nmf-rank-budget/SKILL.md) |
| 8.3.1.2 | 476 | Cited | [Backtrack a projected factor update](skills/fmp-nmf-step-size/SKILL.md) |
| 8.3.1.3 | 477 | Cited | [Check NMF gradients before tuning the solver](skills/fmp-nmf-gradient/SKILL.md) |
| 8.3.1.4 | 479 | Cited | [Fit a nonnegative spectrogram model](skills/fmp-nmf-fit/SKILL.md) |
| 8.3.2 | 481 | Group | See 8.3.2.1, 8.3.2.2, 8.3.2.3 |
| 8.3.2.1 | 482 | Related | [Guide templates and activation windows](skills/fmp-nmf-score-support/SKILL.md) (cites §8.3.2.2) |
| 8.3.2.2 | 483 | Cited | [Guide templates and activation windows](skills/fmp-nmf-score-support/SKILL.md) |
| 8.3.2.3 | 485 | Related | [Guide templates and activation windows](skills/fmp-nmf-score-support/SKILL.md) (cites §8.3.2.2) |
| 8.3.3 | 486 | Group | See 8.3.3.1, 8.3.3.2, 8.3.3.3 |
| 8.3.3.1 | 487 | Cited | [Reconstruct groups from fitted factors](skills/fmp-nmf-group-masks/SKILL.md) |
| 8.3.3.2 | 488 | Related | [Edit an isolated event with a preserved remainder](skills/fmp-event-edit-residual/SKILL.md) (cites §8.3.3.3) |
| 8.3.3.3 | 489 | Cited | [Edit an isolated event with a preserved remainder](skills/fmp-event-edit-residual/SKILL.md) |
| 8.4 | 490 | Group | See 8.4.1, 8.4.2, 8.4.3 |
| 8.4.1 | 491 | Related | [Reserve ambiguous spectral bins for a residual](skills/fmp-hpss-residual/SKILL.md) (cites §8) |
| 8.4.2 | 492 | Cited | [Separate bass pitch evidence from kick attacks](skills/fmp-bass-tracking/SKILL.md) |
| 8.4.3 | 494 | Cited | [Test source separation priors](skills/fmp-nmf-priors/SKILL.md) |
