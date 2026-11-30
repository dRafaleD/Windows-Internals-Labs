# Day 34 — FILETIME Interval Corroboration and Conflict

## Concept

Intersect closed FILETIME intervals only when observations refer to the same event with credible bounded clock errors. Disjoint intervals signal conflicting assumptions or observations, not an average timestamp.

## Worked example

[100,120] ∩ [110,130] = [110,120]; [100,110] ∩ [111,120] = ∅.

## Run locally

```sh
python lab.py
python -m unittest -v test_lab.py
```

Inspect [implementation](lab.py) and [regression tests](test_lab.py). Predict the negative and boundary outcomes before running.

## Mini challenge

Add a third interval touching a single endpoint and discuss conditional certainty.

## Evidence limits

Use only the supplied synthetic data. Document assumptions and unknown outcomes; this is not a production control.
