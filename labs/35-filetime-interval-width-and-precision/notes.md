# Day 35 — FILETIME Interval Width and Precision

## Concept

FILETIME uses 100 ns ticks, but observation precision may differ. Intersect closed uncertainty intervals with integer arithmetic; a width of zero is a point, not an empty interval. Width does not prove clock accuracy.

## Worked example

[100,120] ∩ [110,130] = [110,120], width 10 ticks = 1 µs. [100,110] ∩ [110,120] = [110,110].

## Local practice

1. Read [the implementation](lab.py); predict the example's outcome.
2. In this directory run:

```sh
python -m unittest -v test_lab.py
```

3. Review [the regression tests](test_lab.py) and identify each boundary condition.
4. Change one synthetic input and record expected versus observed results.

## Mini challenge

Keep each source interval and flag disjoint observations without discarding them.

## Review

- Which assumptions are needed for the result?
- Which boundary case changes the decision?
- What does this model not establish about a real system?

Use synthetic local data only; no external service is required.

[🇹🇷 Türkçe](notes.tr.md)
