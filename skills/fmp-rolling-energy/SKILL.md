---
name: fmp-rolling-energy
description: "Reduce repeated sample operations when adjacent onset windows differ by one sample."
---

# Update rectangular energy in constant time

Reduce repeated sample operations when adjacent onset windows differ by one sample.

1. Fix a window width and boundary convention. Square each sample in the first full window, retain those squares in a circular buffer and sum them.
2. At each advance subtract the oldest square, replace it with the incoming square and add that value. Keep window timestamps identical to direct summation.
3. Compare against independently summed windows across silence and abrupt level changes. Count arithmetic separately from buffer access.

## Check

For samples [2, −1, 3, 0, 4] and width three, valid energies are 14, 10 and 25. Initialization takes five arithmetic operations and two advances take six more, versus fifteen for independent sums.

## Watch for

Tapered weights change contributions of retained samples. Long streams may require periodic recomputation to bound rounding drift.

## Deliver

Return operation counts, maximum energy discrepancy and its window position.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §6 · PDF 375–375. The procedure and check are independent applications.

Keywords — rolling energy sum | rectangular window optimization | circular buffer onset
