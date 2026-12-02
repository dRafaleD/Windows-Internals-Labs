# Day 36 — FILETIME Multiple Source Interval Review

## Concept

When multiple observations describe the same hypothesized instant, their closed FILETIME uncertainty intervals can be intersected with integer ticks. Preserve source identifiers and distinguish missing observations from inconsistent observations. Overlap means mathematical compatibility, not proof of independent sources, correct clocks or a shared event.

## Worked example

[100,130], [110,140], [115,120] intersect at [115,120]. Adding [121,125] makes the full intersection empty; retain all source IDs.

## Local practice

Read the [implementation](lab.py) and predict the result.

```sh
python -m unittest -v test_lab.py
```

Change a boundary case in the [tests](test_lab.py) and record the result.

## Mini challenge

Create a synthetic timeline with compatible, contradictory and missing observations. Keep the raw intervals separately and explain what evidence would justify treating them as the same event.

## Review

- Which assumptions are required?
- Which inputs are rejected?
- What does this result not prove?

Use synthetic local examples only.

[Türkçe](notes.tr.md)
