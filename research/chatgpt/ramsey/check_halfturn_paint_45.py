"""Try the mirror-stage color rule at a half-turn, without a catalogue."""
from fractions import Fraction
from collections import Counter
from itertools import combinations
from check_color_selected_moves import trial,H,key

for side in (True,False):
    peak,old,_=trial(side); r=peak[0]
    mids=Counter(tuple(Fraction(a+b,2) for a,b in zip(x,y)) for x,y in combinations(peak,2))
    # Maximize overlap, then minimize squared distance to the retained root.
    def rank(q): return mids[q],-sum((a-b)**2 for a,b in zip(q,r))
    candidates=set(mids)-set(peak)
    best=max(map(rank,candidates)); q,=[v for v in candidates if rank(v)==best]
    mov=[x for x in peak if H(q,x) not in peak]; core=set(peak)-set(mov)
    colors=old.copy()
    for x,y in combinations(mov,2): colors[key(H(q,x),H(q,y))]=old[key(x,y)]
    for x in mov:
        for y in core: colors[key(H(q,x),y)]=old[key(x,H(q,y))]
        for y in mov:
            if x!=y: colors[key(H(q,x),y)]=not old[key(x,y)]
    # Leave mate edges unset. Count obstructions involving only forced edges.
    sites=peak+[H(q,x) for x in mov]
    for n,c in [(4,True),(5,False)]:
        bad=sum(all(colors.get(key(a,b)) is c for a,b in combinations(s,2)) for s in combinations(sites,n))
        print('side',side,'center',tuple(map(str,q)), 'forced forbidden',n,':',bad)
