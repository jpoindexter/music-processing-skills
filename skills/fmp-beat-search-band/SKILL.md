---
name: fmp-beat-search-band
description: "Measure the speed and accuracy tradeoff of limiting candidate gaps during beat tracking."
---

# Bound beat predecessor search

Measure the speed and accuracy tradeoff of limiting candidate gaps during beat tracking.

1. Choose inclusive gap limits in frames. Round the lower limit up and the upper limit down. Exclude zero and retain a fresh start at every frame.
2. For each allowed gap shorter than the recording, count one comparison per frame after that gap. Sum these counts and compare with unrestricted predecessor pairs.
3. Run both searches on identical novelty and penalty inputs. Rescore both paths under the original objective and inspect the first excluded winning edge.

## Check

For eight frames and gaps 2 through 4, the search visits 6 + 5 + 4 = 15 predecessor pairs instead of 28. A gap of five cannot survive.

## Watch for

A restricted optimum cannot exceed the unrestricted score. Ties may change the path without any score loss.

## Deliver

Report pair counts, elapsed time, score loss and excluded intervals.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §6 · PDF 376–377. The procedure and check are independent applications.

Keywords — beat predecessor pruning | bounded gap search | beat tracker complexity
