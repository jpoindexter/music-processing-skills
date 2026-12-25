---
name: fmp-piano-roll
description: "Build a piano roll from note events while preserving onset and release semantics."
---

# Rasterize event intervals

Build a piano roll from note events while preserving onset and release semantics.

1. Choose a time origin, pitch axis and frame duration. Keep raw intervals as the editable source of truth.
2. Use half-open note spans. For any-overlap cells, floor the start index and round the exclusive end up. Clip to the requested view and omit empty spans.
3. Choose a documented overlap rule for the same pitch, such as active count or maximum velocity. Store attacks separately when retriggers matter.

## Check

A note spanning [15,30) ms occupies cells 1 and 2 on a 10 ms grid. A new note at 30 ms starts in cell 3. No phantom overlap should occur.

## Watch for

Adjacent repeated notes merge in an occupancy-only image. Check the onset layer before inferring sustained notes.

## Deliver

Return the cell convention, dimensions, collisions and boundary test.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §1.2.1 · PDF 37–39. The procedure and check are independent applications.

Keywords — piano roll | note raster | polyphony | event quantization
