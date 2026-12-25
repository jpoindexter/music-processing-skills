---
name: fmp-alignment-boundaries
description: "Diagnose a sequence matcher that forces unrelated material into the path or silently skips required content."
---

# Choose audio alignment boundaries

Diagnose a sequence matcher that forces unrelated material into the path or silently skips required content.

1. Mark which ends of each sequence must participate and whether an interior omission can occur. Separate duration changes from missing material.
2. Use global alignment for two complete timelines, a free reference start and end for excerpt search, or a local restart when both recordings may have unrelated edges.
3. If interior blocks may be absent, define an explicit skip cost or return separate correspondences. Inspect which frames remain uncovered on each side.

## Check

For three query frames embedded exactly at reference indices 4 through 6 of ten, excerpt search must cover all three rows while ignoring seven reference frames. A global path must touch both reference endpoints.

## Watch for

Unlimited free skips can reduce evidence to isolated coincidences. Require meaningful aligned coverage and test a distractor.

## Deliver

Specify allowed starts, stops, steps, skips and measured coverage.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §7.4.4 · PDF 428–429. The procedure and check are independent applications.

Keywords — alignment endpoint policy | global versus local matching | partial correspondence gaps
