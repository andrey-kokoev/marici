"""Audit the 2-by-2 blue-four rectangle certificate on the forced-group misses."""
from itertools import combinations
from ramsey35_member_profile import catalogue


def audit(n, edges):
    a = [0]*n
    for i,j in edges:
        a[i] |= 1<<j
        a[j] |= 1<<i
    ss = [0]
    for i,neighbors in enumerate(a):
        ss += [s | 1<<i for s in ss if not s & neighbors]
    F = {s for s in ss if s.bit_count()==4}
    if any(all(s&t for t in F) for s in ss): return 'live'
    G = {s&t for s,t in combinations(F,2) if (s&t).bit_count()==3 and (s^t) not in ss}
    if not any(all(s&t for t in G) for s in ss): return 'groups'
    # Each opposite pair of groups is fully red across. Such groups have
    # disjoint members. All four unions must be four distinct blue fours.
    pairs = [s for s in ss if s.bit_count()==2]
    def conflict(s,t):
        return all(a[i]&t==t for i in range(n) if s>>i&1)
    sides = [(s,t) for s,t in combinations(pairs,2) if conflict(s,t)]
    for (x,y),(z,w) in combinations(sides,2):
        if all(p|q in F for p in (x,y) for q in (z,w)): return 'rectangle'
    return 'miss'


if __name__=='__main__':
    from collections import Counter
    for n in range(1,14):
        c=Counter(); misses=[]
        for idx,edges in enumerate(catalogue(n),1):
            k=audit(n,edges);c[k]+=1
            if k=='miss': misses.append(idx)
        print(n,dict(c),'unexplained records',misses)
