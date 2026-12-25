---
name: fmp-duplicate-relink
description: "Check whether a replacement file can preserve existing cue positions after a library move or re-encode."
---

# Verify duplicate and relink candidates

Check whether a replacement file can preserve existing cue positions after a library move or re-encode.

1. Collect stored recording fingerprints or authorized reference excerpts from separated regions. Preserve original asset identifiers, durations and cue times.
2. Match each region against proposed replacements. Subtract original region start from candidate start and compare offsets within a tolerance set by frame resolution.
3. Require coverage near both ends and around important cues. Check that shifted cues land inside the candidate. Leave ambiguous matches for review and preserve original links.

## Check

At 20 ms tolerance, starts 5, 40 and 85 seconds matching 7, 42 and 87 imply a 2 second delay. A final match at 88 instead blocks constant translation.

## Watch for

A shared intro can identify a different edit. Require independent interior evidence before proposing a relink.

## Deliver

List candidates, offset spread, uncovered regions and proposed cue changes. Fingerprints alone cannot certify byte identity.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §7.1.1 · PDF 380–383. The procedure and check are independent applications.

Keywords — missing file relink | duplicate recording evidence | cue offset transfer
