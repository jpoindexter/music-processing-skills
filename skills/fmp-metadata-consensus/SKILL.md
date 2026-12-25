---
name: fmp-metadata-consensus
description: "Propose missing library tags when a fingerprint identifies the recording but several releases share that audio."
---

# Reconcile song metadata across releases

Propose missing library tags when a fingerprint identifies the recording but several releases share that audio.

1. Start from accepted recording matches in an authorized catalog. Separate different edits or masters before combining any metadata. Keep every plausible release for the matched recording.
2. Compare artist and title separately from album, artwork, track number and release date. Normalize trivial whitespace and case for comparison while retaining source spellings. Mark missing, disagreeing and user-edited fields.
3. Suggest a blank field only when every remaining source supplies the same value. Require independent release evidence such as a matching catalog identifier for a disputed album or cover. Return a proposed diff without changing files.

## Check

Two releases agree on artist and title but disagree on album and artwork. If all four tags are blank, propose two values and leave two unresolved.

## Watch for

A stronger audio match cannot distinguish releases with identical audio. Preserve curated tags even when the catalog disagrees.

## Deliver

Return source IDs, current and proposed fields, conflicts and the next piece of release evidence needed.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §7.4.1 · PDF 424–424. The workflow and example are independent applications.

Keywords — album cover ambiguity | missing artist tags | metadata correction | release identity
