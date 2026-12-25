# Scope and evidence

The reference is Meinard Müller, [Fundamentals of Music Processing](https://doi.org/10.1007/978-3-319-21945-5), Springer, **2015**. The 2015 edition and the later edition have different pagination. Section IDs are the preferred lookup key. This independent project has no affiliation with the author or publisher.

All 509 PDF pages were screened through the embedded text layer. Unlimited OCR also processed 54 distinct pages locally across all eight chapters. Both extraction methods can misread symbols. Use the section references to check the basis of each independent example.

| OCR pass | Pages | PDF viewer indices |
|---|---:|---|
| Tables, formulas and sparse text | 26 | 9, 12, 15, 17, 26, 30–32, 50, 59, 99, 162, 242, 266, 270, 272, 274, 276, 280, 286, 307, 324, 355, 390, 443, 457 |
| Exercises and methods | 12 | 139, 160, 191, 209, 222, 261, 326, 377, 436, 474, 501, 502 |
| Chapter audit | 16 | 51, 54, 75, 76, 90, 109, 117, 128, 136, 137, 181, 259, 310, 376, 434, 493 |

| Topic | PDF pages screened | Procedures |
|---|---:|---:|
| Front matter and notation guide | 1–26 | Context |
| Representations, events and displays | 27–63 | 18 |
| Digital signals and spectral analysis | 64–139 | 28 |
| Alignment across recordings | 140–191 | 25 |
| Segmentation and repeated structure | 192–261 | 22 |
| Tonal evidence and sequence models | 262–326 | 22 |
| Onsets, tempo and beat timing | 327–377 | 22 |
| Matching and retrieving recordings | 378–436 | 22 |
| Separation and pitch contours | 437–502 | 22 |
| Index | 503–509 | Cross-check |

The first review yielded 124 procedures. A follow-up review added 28. An audit of all eight chapters added 29 more, including gain diagnostics, uncertainty in chord estimates and matching edited recordings. The [index](CATALOG.md) identifies the direct basis of each procedure. Its cited spans cover 396 distinct PDF pages. The remaining pages include supporting definitions, examples, references and exercises. Screening is distinct from individually validating every derivation or reproducing every exercise.

A procedure earns its own entry when the inputs, decision or failure mode differ. Several sections inform multiple applications. Conversely, repeated definitions share one procedure. Application ideas such as offline file relinking and waveform display rules are our own adaptations. The collection contains no book pages, OCR dumps or companion media.

## Verification boundaries

- `python3 run.py check` verifies the structure of the records, the links in workflows, the numerical lab examples and one integrated timing example.
- `python3 scripts/check.py` also probes keyword selection, a shifted clock, expected attenuation, a signal that cannot be reproduced by a gain adjustment, unsuitable input and a disposable installation. The examples check a deliberately small calculation under explicit assumptions.
- No claim is made that every procedure has run against live media, that a particular app meets a performance target or that a human listener will hear a given offset.
