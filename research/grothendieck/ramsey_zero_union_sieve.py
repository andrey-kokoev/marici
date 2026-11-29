"""Local zero certificates, checked against a separate edge-deletion transform.
A candidate support must be exactly covered by selected bad cliques. A private
pair forces its clique. An optional clique already covered by forced cliques is
a sign-reversing toggle. These tests themselves need no deletion deck."""
from collections import Counter
from functools import reduce
from itertools import combinations
from operator import or_
from ramsey_unlabeled_union_transform import solve

def sieve(G,cliques):
    C=[h for h in cliques if (G&h)==h]
    if reduce(or_,C,0)!=G:return 'uncovered pair'
    unique=multiple=0
    for h in C:multiple|=unique&h;unique|=h
    private=unique&~multiple;forced=reduce(or_,(h for h in C if h&private),0)
    if any(not h&private and (h&forced)==h for h in C):return 'optional toggle'
    return 'survives'

def audit(P,orbits,weights):
    n=1+max(P[-1]);cl=[sum(1<<P.index(p) for p in combinations(t,2)) for t in combinations(range(n),3)];stats=Counter();miss=[]
    for G,w in weights.items():
        reason=sieve(G,cl);assert reason=='survives' or w==0;stats[reason,bool(w)]+=1
        if reason=='survives' and w==0:miss.append(G)
    print(n,stats,'first unexplained zero',None if not miss else [p for i,p in enumerate(P) if min(miss,key=int.bit_count)>>i&1])
if __name__=='__main__':
 for n in (5,6,7):solve(n,3,4,audit)
