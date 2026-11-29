"""For three disjoint short triples, guess ONLY the three unused sites D. No
center row is chosen. Build forced color inequalities on the other nine sites.
A 4-clique in these inequalities excludes D without a coloring search."""
from itertools import combinations
from collections import Counter
from ramsey_uniform_miss_rule import levels,parents

def shadow(g,D):
 n=len(g);V=set(range(n));W=sorted(V-set(D));A=list(g);D=set(D)
 for d in D:
    N=[x for x in W if g[d]>>x&1]
    if len(N)<3:return None
    if len(N)==3:
        for x,y in combinations(N,2):A[x]|=1<<y;A[y]|=1<<x
 for t in combinations(V,4):
    if any(g[x]>>y&1 for x,y in combinations(t,2)):continue
    U=set(t)-D
    if len(U)<2:return None
    if len(U)==2:
        x,y=U;A[x]|=1<<y;A[y]|=1<<x
 return W,A

def audit(g):
 stat=Counter();survive=[]
 for D in combinations(range(12),3):
    S=shadow(g,D)
    if S is None:stat['local']+=1;continue
    W,A=S
    if any(all(A[x]>>y&1 for x,y in combinations(t,2)) for t in combinations(W,4)):stat['clique']+=1;continue
    # T is the portion of the long row on D. Outside T, any two missed
    # sites in D must be linked. A site already in a short row can join
    # the long row only if its core degree is <=3 (global degree <=5).
    def possible(T):
        if any(g[x]>>y&1 for x,y in combinations(T,2)):return False
        if any(not (g[x]>>y&1) for x,y in combinations(set(D)-set(T),2)):return False
        return len(T)+sum(g[w].bit_count()<=3 and all(not (g[w]>>x&1) for x in T) for w in W)>=4
    if not any(possible(T) for k in range(4) for T in combinations(D,k)):
        stat['long capacity']+=1;continue
    stat['open']+=1;survive.append(D)
 return stat,survive
if __name__=='__main__':
 for i,g in enumerate(parents(12,levels())):
    if sum(x.bit_count() for x in g)==44:print(i,audit(g)[0])
