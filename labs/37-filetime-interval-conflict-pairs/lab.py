from itertools import combinations

def conflicts(rows):
    seen=set()
    for source,low,high in rows:
        if not isinstance(source,str) or not source or source in seen:
            raise ValueError("invalid source")
        if type(low) is not int or type(high) is not int or not 0<=low<=high<2**64:
            raise ValueError("invalid interval")
        seen.add(source)
    return sorted(tuple(sorted((a,b))) for (a,l,h),(b,x,y) in combinations(rows,2)
                  if h<x or y<l)

if __name__=="__main__":
    assert conflicts([("a",1,3),("b",3,5),("c",6,8)])==[("a","c"),("b","c")]
    assert conflicts([("a",1,2),("b",2,3)])==[]
    assert conflicts([])==[]
    print("3 checks passed")
