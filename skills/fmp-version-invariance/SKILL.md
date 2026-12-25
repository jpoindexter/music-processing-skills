---
name: fmp-version-invariance
description: "Test which edits should preserve a match when searching for related performances."
---

# Choose tolerances for version search

Test which edits should preserve a match when searching for related performances.

1. Label pairs for one use case, separating different performances of a work from safe replacements of a recording. Include hard negatives with a common sample or similar harmony.
2. Stratify examples by tempo, key, instrumentation and order changes. Hold the decision threshold fixed while enabling one tolerance at a time and then selected combinations.
3. Compare recovered positives and newly accepted negatives on held-out works. Choose the narrowest configuration meeting the stated error limits. Keep file replacement a separate decision.

## Check

Allowing transposition recovers 3 of 5 missed versions but adds 2 mistaken matches among 40 negatives. If the absolute budget is one false match, that configuration fails.

## Watch for

Permitting independent pitch shifts at every frame can make unrelated progressions appear equivalent.

## Deliver

Return accepted edit classes, counts by modification, tested combinations and remaining confusions.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §7.3.1.2 · PDF 410–412. Independent application and example.

Keywords — version invariance | cover modifications | edit tolerance
