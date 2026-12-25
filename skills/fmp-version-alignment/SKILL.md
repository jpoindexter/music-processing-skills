---
name: fmp-version-alignment
description: "Identify possible covers when introductions, endings or section order differ across recordings."
---

# Rank alternate versions by shared passages

Identify possible covers when introductions, endings or section order differ across recordings.

1. Compare normalized chroma across recordings. Assign positive scores to distinctive matches and negative scores to weak cells so unrelated regions interrupt a path.
2. Accumulate the best score at each cell using allowed forward steps and a zero restart. Limit slopes to discourage long runs through stationary material.
3. Backtrack from the largest positive cell to the restart. Rank recordings by peak score and inspect the supporting intervals on both timelines.

## Check

With diagonal steps alone and scores [-4,3,2,-1,3,-9], the winning segment covers positions 2 through 5 counting from one and scores 7. An all-negative grid yields no match.

## Watch for

Short common patterns can inflate rankings. Compare matched duration and test unrelated recordings with similar accompaniment.

## Deliver

Show ranked identifiers, segment pairs, path scores, penalties and ambiguous matches.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §7.3.2 · PDF 412–417. The procedure and check are independent applications.

Keywords — cover version ranking | local chroma alignment | shared passage score
