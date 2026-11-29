def compare(a, b):
    for low, high in (a, b):
        if not (type(low) is int and type(high) is int and 0 <= low <= high <= 2**64 - 1):
            raise ValueError("invalid FILETIME interval")
    if a[1] < b[0]:
        return "before"
    if b[1] < a[0]:
        return "after"
    return "indeterminate"

if __name__ == "__main__":
    assert compare((100, 110), (111, 120)) == "before"
    assert compare((111, 120), (100, 110)) == "after"
    assert compare((100, 110), (110, 120)) == "indeterminate"
    assert compare((100, 100), (100, 100)) == "indeterminate"
    try:
        compare((10, 9), (100, 120))
    except ValueError:
        pass
    else:
        raise AssertionError("invalid interval accepted")
    print("5 cases passed")
