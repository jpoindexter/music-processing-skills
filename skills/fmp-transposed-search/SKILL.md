---
name: fmp-transposed-search
description: "Retrieve a transposed passage while requiring one consistent pitch class rotation throughout each proposed match."
---

# Search across unknown key shifts

Retrieve a transposed passage while requiring one consistent pitch class rotation throughout each proposed match.

1. Choose a fixed alignment method and define positive rotation as moving each query chroma bin toward larger indices modulo twelve.
2. Run the complete alignment separately for each of twelve rotations. Preserve cost and path information for each shift at every candidate position.
3. Take the minimum across rotations at each position, retaining the winning rotation and ties. Recover the interval using that same rotation.

## Check

For two frames with costs [0,4] at shift 2 and [3,0] at shift 5, mean costs are 2 and 1.5. If other shifts cost more, choose 5. A zero result is invalid.

## Watch for

Minimizing independently at each frame allows arbitrary key changes. Pool over a whole alignment before comparing rotations.

## Deliver

Provide intervals, rotation direction, winning costs and competing shifts.

## Basis

[Meinard Müller, Fundamentals of Music Processing (2015)](https://doi.org/10.1007/978-3-319-21945-5) · §7.2.3 · PDF 405–407. The procedure and check are independent applications.

Keywords — transposition invariant retrieval | chroma shift sweep | key shifted passage
