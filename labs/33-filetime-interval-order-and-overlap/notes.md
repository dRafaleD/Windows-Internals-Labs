# Day 33 — FILETIME Interval Order and Overlap

## Learning objectives

FILETIME uses 100-ns ticks since 1601 UTC. Model uncertainty as closed integer intervals; strict ordering is justified only when one upper endpoint is less than the other's lower endpoint.

## Worked example

[100,110] and [111,120] are ordered; [100,110] and [110,120] overlap at a boundary.

## Local exercise

Run the companion `lab.py` on the supplied synthetic cases. Predict each result first, then compare with the assertions. No network, credentials or real artifacts are needed.

## Review questions

1. What invariant must hold before returning a positive conclusion?
2. What happens at the boundary in the example?
3. Which conclusions remain unsupported by this model?

## Mini challenge

Add one empty-input case, one exact-boundary case and one conflicting-input case where applicable. Document the expected outcome before running it.

## Limits

This is a teaching model, not a production security control. Keep unknown results distinct from verified negatives.
