---
name: fmp-shingle-search
description: "Shortlist recordings by overlapping chroma windows before excerpt alignment."
---

# Shortlist recordings with chroma shingles

Shortlist recordings by overlapping chroma windows before excerpt alignment.

1. Fix feature rate, normalization, width and stride. Index flattened windows with recording IDs and start frames.
2. Retrieve approximate neighbors per query window. Count distinct query starts per recording to discount duplicate postings.
3. Align finalists against the full query. Compare recall and lookup counts against longer windows at several tempo scales.

## Check

For 17 frames, width 5 and stride 3, expect starts 0, 3, 6, 9 and 12. Hits at 6, 6 and 9 yield support 2.

## Watch for

Queries shorter than one window need direct comparison.

## Deliver

Return shortlist recall, query window count and verified alignments.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §7.4.2 · PDF 426–426. The procedure and check are independent applications.

Keywords — chroma shingle search | approximate neighbors | audio matching index
