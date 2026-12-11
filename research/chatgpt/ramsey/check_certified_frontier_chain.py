"""Partial boundary proof followed by live local writes. No pole or order input.
A new/new pair is represented only by forced-sign predicates on seed rows,
not by a variable choosing its sign. SAT on this projection is not a fill."""
from itertools import combinations
from pysat.solvers import Solver
from pysat.card import CardEnc
from pysat.formula import IDPool
from check_frontier_local_writes import write_step
from check_square_frontier_chain import inverse


def ceiling(oldmax,k):
    hi=k-1;bound=1+hi+oldmax
    return bound-(bound*hi%2) # at the bound every first degree must be hi


def boundary(g,k):
    old=tuple(g);N=ceiling(len(old),k);new=tuple(range(len(old),N));V=old+new;hi=k-1;lo=N-1-len(old)
    pool=IDPool();s=Solver(name='g4');T=pool.id();s.add_clause([T]);edge=lambda i,j:tuple(sorted((i,j)))
    def conjunction(lits):
        ls=set(lits)-{T}
        if -T in ls or any(-v in ls for v in ls):return -T
        if not ls:return T
        if len(ls)==1:return next(iter(ls))
        z=pool.id();s.add_clause([z]+[-v for v in ls]);
        for v in ls:s.add_clause([-z,v])
        return z
    OR=lambda ls:-conjunction([-v for v in ls]);E={};F={}
    for i,j in combinations(old,2):E[edge(i,j)]=T if j in g[i] else -T
    for i in old:
        for j in new:E[edge(i,j)]=pool.id()
    F={z:-v for z,v in E.items()}
    for i,j in combinations(new,2):
        z=edge(i,j);F[z]=OR([conjunction([E[edge(v,i)],E[edge(v,j)]]) for v in old]);E[z]=OR([conjunction([F[edge(v,t)] for v in q for t in (i,j)]) for q in combinations(old,k-2) if all(b not in g[a] for a,b in combinations(q,2))]);s.add_clause([-E[z],-F[z]])
    for i in V:
        for dic,b in ((E,hi),(F,len(old))):
            xs=[dic[edge(i,j)] for j in V if j!=i];b-=xs.count(T);xs=[v for v in xs if abs(v)!=T];s.append_formula(CardEnc.atmost(xs,b,vpool=pool).clauses)
    for k0,d in ((3,E),(k,F)):
        for q in combinations(V,k0):s.add_clause([-d[edge(i,j)] for i,j in combinations(q,2)])
    # A forced new first link needs a possible terminal deletion witness.
    for z,val in E.items():
        if not set(z)&set(new):continue
        ws=[conjunction([-E[edge(i,j)] for i,j in combinations(z+r,2) if edge(i,j)!=z]) for r in combinations([v for v in V if v not in z],k-2)]
        s.add_clause([-val]+ws)
    empty=[conjunction([F[edge(i,j)] for i in old]) for j in new];assert s.solve()
    zero=s.solve(assumptions=[-v for v in empty]);two=s.solve(assumptions=empty[:2]);s.delete();return N,zero,two


def audit():
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)};cache={}
    for a in seed:
        for h in seed[a]:
            m=a,h;g=seed;tag=None;seen={}
            def visit():
                obs=m,tag,{(i,j,j in ns) for i,ns in g.items() for j in g if i!=j};assert seen.setdefault(len(g),obs)==obs
            visit()
            for _ in range(2):
                for k in (4,5):
                    key=(k,tuple(frozenset(g[i]) for i in range(len(g))))
                    if key not in cache:cache[key]=boundary(g,k)
                    N,zero,two=cache[key];assert not zero and not two,(k,zero,two)
                    G,r=write_step(g,m,tag,k,N);assert r[-1]==0
                    for qsize,sign in ((3,True),(k,False)):
                        assert all(not all((v in G[u])==sign for u,v in combinations(q,2)) for q in combinations(G,qsize))
                    if tag is None:tag=len(g)
                    g=G;visit()
                for k in (5,4):
                    prevmax=len(seed)
                    for step in range(4,k):prevmax=ceiling(prevmax,step)
                    (g,tag),=inverse(g,m,tag,k,prevmax);visit()
    print('derived ceilings and pole multiplicity exclusions:',set(cache.values()),'; all ten marks passed twice')

if __name__=='__main__':audit()
