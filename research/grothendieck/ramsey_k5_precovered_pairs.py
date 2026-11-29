"""Five-site core: compare exact triangle-cover enumeration to its dual
alternating sum over triangle-free completions of two precovered pairs."""
from itertools import combinations
from collections import Counter
P=list(combinations(range(5),2));M=(1<<len(P))-1
mask=lambda es:sum(1<<P.index(p) for p in es)
T=[mask(combinations(t,2)) for t in combinations(range(5),3)]
for pairs in [((0,1),(0,2)),((0,1),(2,3))]:
    pre=mask(pairs);cover=Counter();free=Counter()
    for f in range(1<<len(T)):
        u=pre
        for j,t in enumerate(T):
            if f>>j&1:u|=t
        if u==M:cover[f.bit_count()%2]+=1
    for h in range(M+1):
        if h&pre==pre and not any(h&t==t for t in T):free[(M^h).bit_count()%2]+=1
    w=cover[0]-cover[1];assert w==free[0]-free[1]
    print(pairs,'even/odd triangle covers',cover[0],cover[1],'dual',free[0],free[1],'weight',w)
