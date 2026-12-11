"""Extend the seed one reflected site at a time, preserving both pivot signs.
Each local condition concerns at most three incident pairs (one old triangle).
No external solver, preselected sign lists, or projected clauses.
"""
from itertools import combinations,product
from check_hinge_pivots import family


def construct(row,n,pivot):
    edges=list(combinations(range(n),2));p=edges[pivot];given=dict(zip(edges,row));t=dict(given)
    assert not t[p] and all(t[e] for e in combinations(range(5),2))
    stats=[0,0,0]
    def extend(v):
        if v==n:return True
        stats[0]+=1;need=set()
        for tri in combinations(range(v),3):
            old={t[e] for e in combinations(tri,2) if e!=p}
            if len(old)!=1:continue
            c=3-next(iter(old));fan=[(i,v) for i in tri if (i,v)!=p]
            if any(given[e]==c for e in fan):continue
            need.add((c,frozenset(e for e in fan if not given[e])))
        # The same sign on a smaller set implies the larger requirement.
        need=[(c,s) for c,s in need if not any(d==c and z<s for d,z in need)]
        stats[1]=max(stats[1],len(need));unknown=[(i,v) for i in range(v) if not given[i,v] and (i,v)!=p]
        stats[2]=max(stats[2],len(unknown))
        for vals in product((1,2),repeat=len(unknown)):
            t.update(zip(unknown,vals))
            if all(any(t[e]==c for e in s) for c,s in need) and extend(v+1):return True
        return False
    assert extend(5)
    for c in (1,2):
        t[p]=c;assert all(not v or t[e]==v for e,v in given.items())
        assert all(len({t[e] for e in combinations(q,2)})==2 for q in combinations(range(n),4))
    return stats

if __name__=='__main__':
    stats=[construct(r,n,idx[4,4,0]) for r,n,idx in family((0,1,2))]
    print('classes, maximum local requirements, maximum unknown fan size:',len(stats),max(s[1] for s in stats),max(s[2] for s in stats));print('fan visits:',[s[0] for s in stats])
