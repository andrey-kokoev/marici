"""Exact unsigned continuation quotient for signed-inclusion-exclusion terms.
Test on the 8-cycle with opposite chords; reachable consistent prefix selections,
including states whose signed coefficient might cancel. Fixed suffix order."""
from itertools import combinations
from collections import Counter
from functools import reduce
from operator import or_

def extend(u,v,d):
    m,c=d
    if m&(v if c else u):return None
    return (u|m,v) if c else (u,v|m)

def signature(u,v,suffix,n):
    free=((1<<n)-1)^(u|v);blocked=0;tags=[[0]*n for _ in range(2)]
    for j,(m,c) in enumerate(suffix):
        if m&(v if c else u):blocked|=1<<j;continue
        for i in range(n):
            if (free&m)>>i&1:tags[c][i]|=1<<j
    return free.bit_count(),blocked,tuple(tuple(sorted(t for t in row if t)) for row in tags)

def terms(u,v,suffix,n):
    states=[(u,v)]
    for d in suffix:states += [extend(*s,d) if s is not None else None for s in states]
    return tuple(0 if s is None else 1<<(n-(s[0]|s[1]).bit_count()) for s in states)

if __name__=='__main__':
 n=8;E={(i,j) for i,j in combinations(range(n),2) if j-i in (1,4,7)}
 D=sorted([(sum(1<<i for i in t),True) for t in E]+[(sum(1<<i for i in t),False) for t in combinations(range(n),3) if not E.intersection(combinations(t,2))]);states={(0,0)}
 for d in D[:-6]:states |= {r for s in states if (r:=extend(*s,d)) is not None}
 a={};b={};simple={};example=None
 for u,v in sorted(states):
    key=signature(u,v,D[-6:],n);out=terms(u,v,D[-6:],n);assert a.setdefault(key,out)==out and b.setdefault(out,key)==key
    short=key[:2];prior=simple.setdefault(short,out)
    if prior!=out and example is None:example=(short,next((x,y) for x,y in zip(prior,out) if x!=y))
 print('events',len(D),'remaining',6,'prefix states',len(states),'exact signatures',len(a),'coarse collision',example)
