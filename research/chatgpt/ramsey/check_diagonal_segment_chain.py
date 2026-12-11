"""Generate square lifts from old red edges. Detect blockers before editing links.
Retain the largest core; then prefer no edit, then the longest chordless red
segment containing a chosen diagonal. No witness file or desired order is read.
"""
from itertools import combinations
from collections import Counter
from check_segment_retention import parent,retain
from check_segment_core_capacity import grow
from check_longest_segment_growth import independence,paths

from ramsey_matrix_layout import by_label


def extensions(g,k,drop,edit,*,layout=None):
    g=by_label(g,layout)
    n=len(g)
    for omit in (range(n) if drop else [None]):
        h=retain(g,[i for i in range(n) if i!=omit]);N=len(h);F=(1<<N)-1
        edges=[(a,c) for a,c in combinations(range(N),2) if h[a]>>c&1]
        for (a,c),(b,d) in combinations(edges,2):
            if len({a,b,c,d})!=4:continue
            inter=(h[a]|h[c])&(h[b]|h[d]);fixes=set()
            if edit:
                if not inter:continue
                # A single link removal must eliminate every common neighbor.
                z=(inter&-inter).bit_length()-1
                for v in (a,b,c,d):
                    if h[z]>>v&1 and {z,v} not in ({a,c},{b,d}):fixes.add(tuple(sorted((z,v))))
            elif not inter:fixes.add(None)
            for fix in sorted(fixes):
                h2=h[:]
                if fix:
                    u,v=fix;h2[u]^=1<<v;h2[v]^=1<<u
                f1=h2[a]|h2[c];f2=h2[b]|h2[d]
                if f1&f2:continue
                alpha=independence(h2)
                if alpha(F)>=k-1 or alpha(F&~(f1|f2))>=k-4:continue
                for q in [(a,b,c,d),(a,d,c,b)]:
                    arms=[]
                    for j in range(4):
                        v,w,x=(q[(j+i)%4] for i in range(3));arms.append(1<<v|1<<w|(h2[x]&~(h2[v]|h2[w])))
                    yield h2,grow(h2,arms),omit,fix,q

def choose(g,k,*,layout=None):
    g=by_label(g,layout)
    for drop,edit in [(False,False),(False,True),(True,False),(True,True)]:
        choices=list(extensions(g,k,drop,edit))
        if not choices:continue
        cache={};best=None;hist=Counter()
        for h,out,omit,fix,q in choices:
            key=tuple(h)
            if key not in cache:
                mx={}
                for p in paths(h,(1<<len(h))-1):
                    for i,j in zip(p,p[1:]):
                        mx.setdefault(tuple(sorted((i,j))),len(p)) # paths() is longest-first
                cache[key]=mx
            lens=tuple(sorted((cache[key][tuple(sorted((q[j],q[j+2])))] for j in (0,1)),reverse=True));hist[lens]+=1
            # For equal scores use the omission, diagonals, repair and orientation
            # in construction-label order, not their display positions.
            diagonals=tuple(sorted(tuple(sorted(q[i::2])) for i in (0,1)))
            tie=(omit,diagonals,fix,q)
            if best is None or lens>best[0] or (lens==best[0] and tie<best_tie):
                best=(lens,out,omit,fix,q);best_tie=tie
        lens,out,omit,fix,q=best;blue=independence(out)((1<<len(out))-1)
        assert blue<k and all(not(out[i]&out[j]) for i,j in combinations(range(len(out)),2) if out[i]>>j&1)
        print(k,len(g),len(out),'omit',omit,'repair',fix,'diagonal path lengths',lens,'valid orientations',len(choices),'blue',blue,flush=True);return out
    print(k,len(g),'no legal lift in budget',flush=True)

if __name__=='__main__':
    g=parent()
    for k in range(6,10):
        g=choose(g,k)
        if g is None:break
