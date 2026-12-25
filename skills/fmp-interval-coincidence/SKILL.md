---
name: fmp-interval-coincidence
description: "Compare the tuning of two simultaneous fundamentals when their nominal interval hides a small frequency mismatch."
---

# Check partial alignment

Compare the tuning of two simultaneous fundamentals when their nominal interval hides a small frequency mismatch.

1. Keep the original frequencies and any written spellings. Convert the higher to lower frequency ratio to cents with 1200 times its base two logarithm.
2. Subtract the equal tempered target in cents, then repeat with the proposed small integer ratio as the target.
3. Generate integer multiples of both fundamentals up to a shared frequency ceiling. Pair nearby partials and measure their separation in hertz against a declared tolerance.

## Check

For 200 and 301 Hz the third lower partial and second upper partial differ by 2 Hz. A 1 Hz cutoff rejects that pair, while 3 Hz accepts it.

## Watch for

Coincident partials alone cannot establish perceived consonance. Keep timbre and amplitude assumptions explicit.

## Deliver

Return signed tuning errors, candidate partial pairs and the tolerance used.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §5.1.1.2 · PDF 264–268. The procedure and check are independent applications.

Keywords — interval frequency ratio | partial coincidence tolerance | just intonation error
