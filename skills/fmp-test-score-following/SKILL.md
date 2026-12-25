---
name: fmp-test-score-following
description: "Use when a live score follower must track a partial performance and recover after a skip or repeat."
---

# Stress-test causal score following

Use when a live score follower must track a partial performance and recover after a skip or repeat.

1. Replay timestamped feature frames in arrival order against a known score. Record each predicted score position and emission time before exposing the next frame.
2. Run a second replay with the same prefix and a changed future. With deterministic settings, verify that all earlier predictions agree. Test tempo drift and a deliberate jump separately.
3. Set position tolerance and a required run of accurate estimates. Measure recovery from the jump to confirmation, and track processing delay independently.

## Check

At 10 frames per second, a jump at frame 20 followed by the first three consecutive accurate outputs at 24 through 26 confirms recovery after 0.6 seconds with zero processing delay.

## Watch for

Offline traceback can hide lost tracking. Evaluate emitted decisions before any retrospective correction.

## Deliver

Return prefix disagreements, lag distribution, recovery times and unrecovered events.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §3.4.3 · PDF 182–183. The procedure and check are independent applications.

Keywords — online score tracking | causal alignment replay | score jump recovery
