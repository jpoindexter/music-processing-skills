---
name: fmp-comb-tempo
description: "Compare candidate regular beat grids by sliding equally spaced pulse templates across onset strengths."
---

# Score tempo and phase with a pulse comb

Compare candidate regular beat grids by sliding equally spaced pulse templates across onset strengths.

1. Establish the novelty frame rate and analysis origin. For each candidate BPM convert to period in frames as 60 times the rate divided by BPM. For this discrete check retain integer periods and report the effective BPM of any rounded period.
2. For period P test each offset from zero through P minus one. Sum the strengths at offset plus multiples of P in the window. Record pulse count, mean and total. Require repeated support and compare against off-grid energy.
3. Inspect alternative phases and half or double rates. Test the winning phase on the next window using a shared time origin, especially if a few large peaks dominate.

## Check

At 10 Hz, a 20-frame window with unit peaks only at 2, 7, 12 and 17 gives a period-five template four hits at offset two. That is 120 BPM with a 200 ms offset. A period-ten template also reaches a mean of one but covers only two peaks.

## Watch for

This finite template check assumes steady tempo. A sparse slow grid may win on average and a dense fast grid may win on total.

## Deliver

Report effective rates, phase offsets, hit counts, strengths and competing pulse levels.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §6.4.2 · PDF 367–368. The procedure and check are independent applications.

Keywords — comb filter tempo | pulse train template | beat phase search
