"""Frozen recognizer: singleton projected five-demands, common forced neighbor, incompatible axes, cross-coverage of all demands. Proper three-state readout only. Holdout: all 231 two-deletions in record 3. Predict/abstain on the entire panel before scoring. No options enumeration during recognition."""
from itertools import combinations,product
from collections import Counter
from pysat.solvers import Glucose4
from r37_future_equivalence import SRC,decode,induce,independent_sets,options,future

def ids(s):
 while s:
    b=s&-s;s-=b;yield b.bit_length()-1

def recognize(a):
 I=independent_sets(a);n=len(a);cnf=[[-i-1,-j-1] for i,j in combinations(range(n),2) if a[i]>>j&1]+[[i+1 for i in ids(s)] for s in I if s.bit_count()==6]
 with Glucose4(bootstrap_with=cnf) as sol:
    sat=lambda *l:sol.solve(assumptions=list(l))
    if not sat():return
    live=sum(1<<i for i in range(n) if sat(i+1));forced=next((i for i in ids(live) if not sat(-i-1)),None)
    if forced is None:return
    F={s&live for s in I if s.bit_count()==5};D=[s for s in F if not any(t!=s and t&s==t for t in F)]
    singles=sorted(s.bit_length()-1 for s in D if s.bit_count()==1);miss={}
    for i in singles:
        miss[i]={s for s in D if sat(i+1,*[-j-1 for j in ids(s)])}
    for p,q in combinations(singles,2):
        if not sat(p+1,q+1) and sat(-p-1,-q-1) and miss[p].isdisjoint(miss[q]):return p,q,forced

def main():
 G=decode(SRC.read_text().splitlines()[3]);panel=[]
 for deletion in combinations(range(22),2):
    V=[i for i in range(22) if i not in deletion];a=induce(G,V);fit=recognize(a)
    if fit:panel.append((deletion,V,a,fit))
 print('locked',len(panel),'of 231',flush=True);stats=Counter();profiles=Counter()
 for d,V,a,(p,q,c) in panel:
    L=options(a);F=future(a,L);profiles[(len(L),tuple(sorted((sum(s>>p&1 for s in L),sum(s>>q&1 for s in L)))))]+=1
    for s,t in product(L,repeat=2):
        opposite=bool((s>>p & t>>q | s>>q & t>>p)&1)
        for b in (0,1):
            out=not b and opposite;assert out==((t|b<<20) in F[s]);stats[out]+=1
 print('named verdicts',stats,'profiles',profiles)
 if panel:
    d,V,a,(p,q,c)=panel[0];print('first deletion, axes, common',d,V[p],V[q],V[c]);print('type counts',Counter((s>>p&1,s>>q&1) for s in options(a)))
if __name__=='__main__':main()
