MAX_TICK = 2**64 - 1

def review_intervals(observations):
    """Intersect closed integer-tick intervals while retaining source IDs."""
    if not observations:
        return {"status":"missing","intersection":None,"sources":[]}
    seen, lows, highs = set(), [], []
    for source, low, high in observations:
        if not isinstance(source, str) or not source or source in seen:
            raise ValueError("unique source IDs required")
        if type(low) is not int or type(high) is not int or not 0 <= low <= high <= MAX_TICK:
            raise ValueError("invalid interval")
        seen.add(source)
        lows.append(low)
        highs.append(high)
    lower, upper = max(lows), min(highs)
    return {"status":"consistent" if lower <= upper else "conflict",
            "intersection":(lower, upper) if lower <= upper else None,
            "sources":sorted(seen)}
