"""Finite row proof. Ignore site 8 and all constraints with three private child sites."""
from itertools import combinations
from check_frontier_square_glue import run


def rows(a,ids,w):
    inv={v:k for k,v in ids.items()}; states=[frozenset()];print('placement',a)
    for i in range(9,13):
        base=[(i,j) for j in range(13,22)]
        forbidden=[{inv[-v] for v in c} for c in w if all(v<0 and inv[-v][0]==i for v in c)]
        required=[{inv[v] for v in c} for c in w if all(v>0 and 9<=inv[v][0]<=i for v in c) and len({inv[v][0] for v in c})<=2]
        good=[frozenset(q) for k in range(10) for q in combinations(base,k) if not any(s.issubset(q) for s in forbidden)]
        maximal=[q for q in good if not any(q<r for r in good)]
        states=[s|q for s in states for q in maximal if all((s|q)&t for t in required)]
        print(i,'maximal rows',len(maximal),'surviving tuples',len(states))
        if i==11:
            witnesses=([(1,3,9,12,19),(0,5,10,12,20)],(2,12,19,20)) if a[4]==8 else ([(0,3,11,12,14),(0,5,10,12,16)],(2,12,14,16))
            fives,four=witnesses
            for s in states:
                for q in fives:
                    c=tuple(ids[z] for z in combinations(q,2) if z in ids)
                    assert c in w and {v for v in c if inv[v][0]==12}=={ids[12,q[-1]]} and all(inv[v] not in s for v in c)
                assert tuple(-ids[z] for z in combinations(four,2) if z in ids) in w
            print('N-five threats',fives,'force Y four',four)
    assert not states

if __name__=='__main__':run(22,rows)
