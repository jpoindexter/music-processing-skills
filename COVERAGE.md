# Scope and evidence

The reference is Meinard Müller, [Fundamentals of Music Processing](https://doi.org/10.1007/978-3-319-21945-5), Springer, **2015**. The 2015 edition and the later edition have different pagination. Section IDs are the preferred lookup key. This independent project has no affiliation with the author or publisher.

The source review screened all 509 PDF pages through the embedded text layer. A local second pass used Unlimited OCR on 26 selected pages for tables, formulas, sparse text and suspected encoding issues. The page numbers were 9, 12, 15, 17, 26, 30–32, 50, 59, 99, 162, 242, 266, 270, 272, 274, 276, 280, 286, 307, 324, 355, 390, 443 and 457. Both extraction methods can misread symbols. The procedures use independent examples and cite sections for checking.

| Topic | PDF pages screened | Procedures |
|---|---:|---:|
| Front matter and notation guide | 1–26 | Context |
| Representations, events and displays | 27–63 | 12 |
| Digital signals and spectral analysis | 64–139 | 20 |
| Alignment across recordings | 140–191 | 15 |
| Segmentation and repeated structure | 192–261 | 17 |
| Tonal evidence and sequence models | 262–326 | 15 |
| Onsets, tempo and beat timing | 327–377 | 15 |
| Matching and retrieving recordings | 378–436 | 15 |
| Separation and pitch contours | 437–502 | 15 |
| Index | 503–509 | Cross-check |

The first 108 procedures were extended with 16 during gap review. The [index](CATALOG.md) identifies the direct basis of each procedure. Its cited spans cover 366 distinct PDF pages. The remaining pages include supporting definitions, examples, references and exercises. Screening is distinct from individually validating every derivation or reproducing every exercise.

A procedure earns its own entry when the inputs, decision or failure mode differ. Several sections inform multiple applications. Conversely, repeated definitions share one procedure. Application ideas such as offline file relinking and waveform display rules are our own adaptations. The collection contains no book pages, OCR dumps or companion media.

## Verification boundaries

- `python3 run.py check` verifies the structure of the records, the links in workflows, the numerical lab examples and one integrated timing example.
- `python3 scripts/check.py` also probes keyword selection, a shifted clock, unsuitable input and a disposable installation. The examples check a deliberately small calculation under explicit assumptions.
- No claim is made that every procedure has run against live media, that a particular app meets a performance target or that a human listener will hear a given offset.
