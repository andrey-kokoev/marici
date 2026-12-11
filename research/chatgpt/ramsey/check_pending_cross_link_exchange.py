"""Regression for the strict example in the pending cross-link exchange lemma.
Generate from k, not from saved witnesses. Bit masks denote red neighborhoods.
"""
from itertools import combinations

def witness(k):
    m=k-2;A=range(m);B=range(m,2*m);p,x,y,z=range(2*m,2*m+4)
    g=[0]*(z+1)
    def join(a,b):g[a]|=1<<b;g[b]|=1<<a
    for a in A:
        for b in B:
            if (a,b)!=(0,m):join(a,b)
    for a in A:join(a,y)
    for b in B:join(b,z)
    for a,b in [(p,y),(p,z),(0,x),(m,x)]:join(a,b)
    assert not any(g[i]>>j&1 and g[i]&g[j] for i,j in combinations(range(len(g)),2))
    sets=[0]
    for i,row in enumerate(g):sets += [s|1<<i for s in sets if not row&s]
    blue=max(s.bit_count() for s in sets);assert blue==k-1
    return len(g),blue

if __name__=='__main__':
    for k in range(4,11):print(k,*witness(k))
