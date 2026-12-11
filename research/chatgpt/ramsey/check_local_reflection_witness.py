"""Count local witness incidences in each candidate pentagon; no stage argument."""
from itertools import permutations,combinations,product
from collections import Counter
from check_shared_turn_chain import pent_turn,candidates


def records(g,m,o):
    V=set(g)-({o}|g[o] if o is not None else set());a,h=m
    if not {a,h}<=V:return
    for rest in permutations(V-{a,h},3):
        cyc=(a,h)+rest
        if not all((cyc[j] in g[cyc[i]])==(j-i in (1,4)) for i,j in combinations(range(5),2)):continue
        S=frozenset(cyc);b,w,_=pent_turn({v:g[v]&S for v in S},m)
        if o is None:yield S,S,(b,w,a);continue
        for x,y in product(g[o],repeat=2):
            if g[x]&S=={a,b} and g[y]&S=={w}:
                yield S,S|{o,x,y},(b,w,a)


def audit():
    g={i:{(i-1)%5,(i+1)%5} for i in range(5)};stats=Counter()
    for a in g:
        for h in g[a]:
            m=a,h;S,_,r=next(records(g,m,None));o=len(S)
            mids=[M for M in candidates(g,4,8) if list(records(M,m,o))==[(S,frozenset(M),r)]]
            # Reflection plus the two-slot boundary fixes the pole links as well.
            for M in mids:
                hits=0
                for H in candidates(M,5,13):
                    rr=list(records(H,m,o));hits+=rr==[(S,frozenset(M),r)]
                stats[len(mids),hits]+=1
    print('number of first fills, number of second fills with unique exact record:',stats)

if __name__=='__main__':audit()
