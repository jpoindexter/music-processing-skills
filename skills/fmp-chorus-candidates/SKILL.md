---
name: fmp-chorus-candidates
description: "Suggest a chorus or repeated highlight while rejecting short loops and long uninformative matches."
---

# Choose a representative repeat

Suggest a chorus or repeated highlight while rejecting short loops and long uninformative matches.

1. Collect candidate excerpts with all nonoverlapping occurrences and scores. Define an acceptable excerpt length for the intended preview.
2. Compare coverage against match quality and inspect what the excerpt adds over a shorter nested repeat. Downrank near-constant texture if it wins on coverage alone.
3. Check that a phrase boundary and recognizable return support the choice. Keep the label tentative unless independently annotated.

## Check

An eight-second excerpt occurring four times can cover 32 seconds. A two-second loop repeated twenty times covers 40 seconds but fails a six-second minimum preview span.

## Watch for

The strongest repetition may be a verse or backing loop. Keep occurrence evidence separate from a semantic chorus claim.

## Deliver

Return a ranked set of proposed intervals, rejected loops and the evidence needed for a named section.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §4.3.3 · PDF 228–232. The procedure and check are independent applications.

Keywords — chorus detection | highlight selection | hook candidate | loop rejection
