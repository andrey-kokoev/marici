"""Project local bounds onto old-to-new rows. No new-to-new link variables."""
from itertools import combinations
from collections import Counter
from pysat.solvers import Solver
from pysat.card import CardEnc,EncType
from pysat.formula import IDPool
from ramsey_forward_constructor import forward_stages


def audit(L,K,two_slot=False):
    g=list(forward_stages(3,4,2))[-1];old=range(8);C={i for i in old if len(g[i])==3};U=set(old)-C
    R={(1,k):1 for k in range(1,6)}|{(2,k):k for k in range(2,6)}|{(3,3):6,(3,4):9}
    r=lambda a,b:R[tuple(sorted((a,b)))];degree=r(L-1,K)-1;other=r(L,K-1)-1;N=1+degree+other;n=N-8
    pool=IDPool();S=Solver(name='g4');E=lambda i,j:pool.id(('e',i,j));units=lambda lits:S.add_clause(lits)
    def card(lits,lo,hi):
        if hi<0 or lo>len(lits):units([]);return
        if hi<len(lits):S.append_formula(CardEnc.atmost(lits,hi,vpool=pool,encoding=EncType.seqcounter).clauses)
        if lo>0:S.append_formula(CardEnc.atleast(lits,lo,vpool=pool,encoding=EncType.seqcounter).clauses)
    for i in old:card([E(i,j) for j in range(n)],degree-len(g[i]),degree-len(g[i]))
    # Upper common-first counts for an old first / second pair. In the
    # second neighbourhood the other endpoint needs >=other-R(L,K-2) first links.
    A=r(L-2,K)-1;B=degree-max(0,other-r(L,K-2));tight=(degree*A+other*B==degree*(degree-1))
    for i,k in combinations(old,2):
        cap=(A if k in g[i] else B)-len(g[i]&g[k]);both=[]
        for j in range(n):
            u,v=E(i,j),E(k,j);t=pool.id(('and',i,k,j));units([-t,u]);units([-t,v]);units([-u,-v,t]);both.append(t)
        card(both,cap if tight else 0,cap)
    for j in range(n):
        for size,color in ((L-1,True),(K-1,False)):
            for q in combinations(old,size):
                if all((k in g[i])==color for i,k in combinations(q,2)):units([(-1 if color else 1)*E(i,j) for i in q])
    if two_slot:
        # Eliminate the link between two slots. A first clique of L-2
        # common contacts forbids first; a second clique of K-2 common
        # misses forbids second. The two witnesses cannot coexist.
        def witnesses(k,color):
            return [q for q in combinations(old,k) if all((v in g[u])==color for u,v in combinations(q,2))]
        for j,t in combinations(range(n),2):
            for P in witnesses(L-2,True):
                for Q in witnesses(K-2,False):
                    if set(P).isdisjoint(Q):units([-E(i,z) for i in P for z in (j,t)]+[E(i,z) for i in Q for z in (j,t)])
    # Canonical naming by corner count zero vs nonzero is unnecessary. Sort
    # masks lexically to remove permutations before enumerating multisets.
    for j in range(n-1):
        p=[]
        for i in old:
            a,b=E(i,j),E(i,j+1);units(p+[-a,b]);z=pool.id(('eq',i,j));units(p+[a,b,z]);units(p+[-a,-b,z]);p=[-z]
    # Query pole multiplicity without relying on ordering of the masks.
    flags=[];empty=[]
    for j in range(n):
        for I,F,tag in ((C,flags,'C'),(set(old),empty,'all')):
            z=pool.id((tag,j));F.append(z);vs=[E(i,j) for i in I];units([z]+vs)
            for v in vs:units([-v,-z])
    def probe(clauses):
        gate=pool.id();
        for q in clauses:units([-gate]+q)
        return S.solve(assumptions=[gate])
    assert S.solve();print((L,K),N,'zero cornerless?',probe([[-v] for v in flags]),'two cornerless?',probe(CardEnc.atleast(flags,2,vpool=pool).clauses),flush=True)
    for k in range(5):
        # Existential slot with no corner and exactly k spokes.
        sel=[];clauses=[]
        for j in range(n):
            z=pool.id();sel.append(z);clauses.append([-z,flags[j]]);vs=[E(i,j) for i in U]
            clauses.extend([[-z]+q for q in CardEnc.equals(vs,k,vpool=pool).clauses])
        print('spokes',k,probe(clauses+[sel]),flush=True)
    S.delete()

if __name__=='__main__':
    audit(3,5);print('with two-slot tests:');audit(3,5,two_slot=True);audit(4,4)
