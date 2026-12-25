---
name: fmp-subsequence-dtw
description: "Match an entire query inside a longer performance while allowing local timing changes."
---

# Locate a tempo-varying excerpt

Match an entire query inside a longer performance while allowing local timing changes.

1. Put the query on rows and reference on columns of a distance matrix. Copy local costs into the first row and cumulatively sum the first column.
2. Add each remaining cost to the cheapest predecessor above, left or diagonally above left. Save predecessor choices and divide final row costs by query length.
3. Trace each selected final row minimum back to the first query row. Convert both ends to reference times and inspect path slopes.

## Check

For distance rows [8,0,8,8,8], [8,8,0,0,8], [8,8,8,8,0], a zero cost path spans reference columns 1 through 4 using zero based indices.

## Watch for

A minimum identifies the ending column. Subtracting query length loses timing changes and gives the wrong start.

## Deliver

Return matched intervals, normalized costs, path coordinates and suspicious stretches.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §7.2.3 · PDF 402–405. The procedure and check are independent applications.

Keywords — subsequence DTW search | free reference boundaries | variable tempo excerpt
