---
name: fmp-fold-chroma
description: "Use when comparing harmonic content across registers or instruments and octave identity can be discarded."
---

# Fold pitch energy across octaves

Use when comparing harmonic content across registers or instruments and octave identity can be discarded.

1. Check the first row's absolute pitch index and the intended chroma origin. Preserve the input pitch matrix if the caller also needs register.
2. Allocate twelve sums per frame. Add each row's nonnegative energy to its absolute pitch index modulo twelve, rotating the result if the chosen origin differs.
3. Compare frame totals before and after folding on the included pitch range. Move a nonzero row up twelve positions within that range and compare again.

## Check

Place energies 2 and 6 twelve rows apart and 3 one row above the lower entry. Expect two occupied classes with sums 8 and 3 and total 11.

## Watch for

A harmonic can occupy another class. Avoid converting every nonzero class into a separate detected event.

## Deliver

Return the chromagram with class order, pitch range, frame times and largest energy discrepancy.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §3.1.2 · PDF 148–150. The procedure and check are independent applications.

Keywords — chroma extraction | octave folding | pitch class aggregation
