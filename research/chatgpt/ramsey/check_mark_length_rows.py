"""Deterministic row filtering. No SAT calls, reference labels or branch on an edge.
Uses the local parameters (8,3,4) of a legal two-coloring on 17 sites.
"""
from itertools import combinations
from check_mark_length_completion import setup, verify_iso, pair


def bit(i):return 1<<i

def rows(sites,pins):
    n=len(sites); full=bit(n)-1; masks=[[],[]]
    for c in (False,True):
        masks[c]=[sum(bit(j) for j,q in enumerate(sites) if i!=j and pins.get(pair(p,q)) is c) for i,p in enumerate(sites)]
    tris=[[],[]]
    for c in (False,True):
        tris[c]=[sum(bit(i) for i in t) for t in combinations(range(n),3) if all(masks[c][i]&bit(j) for i,j in combinations(t,2))]
    dom=[]
    for i in range(n):
        red=masks[True][i];blue=masks[False][i]; avail=full^(red|blue|bit(i)); options=[]
        for pick in combinations([j for j in range(n) if avail&bit(j)],8-red.bit_count()):
            r=red+sum(bit(j) for j in pick); b=full^(r|bit(i))
            if not any(r&t==t for t in tris[True]) and not any(b&t==t for t in tris[False]):options.append(r)
        dom.append(options)
    while True:
        before=sum(map(len,dom)); print('row candidates:',before)
        for i,j in combinations(range(n),2):
            left=set();right=set(); buckets=[[s for s in dom[j] if bool(s&bit(i))==c] for c in (False,True)]
            for r in dom[i]:
                c=bool(r&bit(j));common=3 if c else 4
                for s in buckets[c]:
                    if (r&s).bit_count()!=common:continue
                    if c:
                        m=r&s
                    else:
                        m=full^(r|s|bit(i)|bit(j))
                    # The common neighbors of the edge's color have no edge
                    # of that color among themselves (it would make a four).
                    if any(m&bit(k) and m&masks[c][k] for k in range(n)):continue
                    left.add(r);right.add(s)
            dom[i]=[r for r in dom[i] if r in left];dom[j]=[s for s in dom[j] if s in right]
        for i,opts in enumerate(dom):
            assert opts
            anyred=0;allred=full
            for r in opts:anyred|=r;allred&=r
            masks[True][i]|=allred;masks[False][i]|=full^(anyred|bit(i))
        if sum(map(len,dom))==before:break
    return dom

if __name__=='__main__':
    sites,_,ordered,metric=setup(); dom=rows(sites,ordered|metric)
    print('remaining per site:',[len(opts) for opts in dom])
    if all(len(opts)==1 for opts in dom):
        red={pair(p,q) for i,p in enumerate(sites) for j,q in enumerate(sites) if i<j and dom[i][0]&bit(j)}
        assert all(0<sum(e in red for e in combinations(f,2))<6 for f in combinations(sites,4))
        verify_iso(sites,red)
