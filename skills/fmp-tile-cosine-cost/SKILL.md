---
name: fmp-tile-cosine-cost
description: "Use when pairwise feature comparisons are slow or a dense alignment matrix exceeds memory."
---

# Tile a cosine cost matrix for alignment

Use when pairwise feature comparisons are slow or a dense alignment matrix exceeds memory.

1. Arrange both inputs as frames by dimensions. Normalize each finite, nonzero row independently, carrying a separate validity mask.
2. Multiply a block of source rows by the transpose of the target rows. Subtract each resulting similarity from one and apply the invalid-pair policy. Limit rounding excursions to the valid cosine range.
3. Feed successive row blocks to the consumer in order. For unit-step DTW carry the previous accumulated row across block boundaries. Budget traceback separately.

## Check

Source rows [3,4] and [0,2] against targets [1,0], [0,1], [0,-1] give cost rows [0.4,0.2,1.8] and [1,0,2]. Producing one row at a time must agree.

## Watch for

Normalizing entire blocks changes the answer when the block size changes. Retaining all blocks defeats the memory savings.

## Deliver

Give the tile dimensions, peak memory, masked rows and maximum deviation from a scalar comparison.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §3 · PDF 190–190. Independent application and numerical check.

Keywords — cosine matrix product | block multiplication | tiled cost matrix
