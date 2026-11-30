def intersect(observations):
    records=list(observations)
    if not records:
        return "missing",None
    seen=set()
    for source,low,high in records:
        if source in seen or not source or type(low) is not int or type(high) is not int or not 0<=low<=high<=2**64-1:
            raise ValueError("invalid observation")
        seen.add(source)
    lower=max(low for _,low,_ in records)
    upper=min(high for _,_,high in records)
    return ("consistent",(lower,upper)) if lower<=upper else ("conflict",None)

if __name__ == "__main__":
    assert intersect([("a",100,120),("b",110,130)])==("consistent",(110,120))
    assert intersect([("a",100,110),("b",111,120)])==("conflict",None)
    print("FILETIME interval smoke checks passed")
