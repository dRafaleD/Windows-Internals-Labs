def sensitivity(rows):
    seen=set()
    for source,low,high in rows:
        if not isinstance(source,str) or not source or source in seen:
            raise ValueError("invalid source")
        if type(low) is not int or type(high) is not int or not 0<=low<=high<2**64:
            raise ValueError("invalid interval")
        seen.add(source)
    result={}
    for source,_,_ in rows:
        other=[(lo,hi) for name,lo,hi in rows if name!=source]
        if not other:
            result[source]="missing"
        else:
            result[source]="compatible" if max(lo for lo,hi in other)<=min(hi for lo,hi in other) else "conflict"
    return result

if __name__=="__main__":
    assert sensitivity([("a",1,3),("b",2,4),("c",9,10)])=={"a":"conflict","b":"conflict","c":"compatible"}
    assert sensitivity([("a",1,1)])=={"a":"missing"}
    assert sensitivity([])=={}
    print("3 checks passed")
