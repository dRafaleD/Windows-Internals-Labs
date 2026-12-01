MAX_TICK = 2**64 - 1

def intersection(a, b):
    for lo, hi in (a,b):
        if type(lo) is not int or type(hi) is not int or not 0 <= lo <= hi <= MAX_TICK:
            raise ValueError("invalid interval")
    lo, hi = max(a[0],b[0]), min(a[1],b[1])
    return None if lo > hi else (lo, hi, hi-lo)
