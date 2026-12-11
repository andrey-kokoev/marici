"""Finite-horizon support probes for three mutually negative additions.
A coordinate tests stay by minimum degree of the filtered top coefficient on the current host.
Compare with an independent suffix-language replay and exhaust all automorphism-stable panels.
"""
from itertools import permutations,combinations
from ramsey_three_cover_levels import parents,rows
from ramsey_three_cover_fibers import probe


def panels(g,I):
    n=len(g);perms=[p for p in permutations(range(n)) if all((g[i]>>j&1)==(g[p[i]]>>p[j]&1) for i,j in combinations(range(n),2))]
    def move(s,p):return sum(1<<p[i] for i in range(n) if s>>i&1)
    orb=sorted({sum(1<<I.index(k) for k in {move(s,p) for p in perms}) for s in I})
    assert sum(o.bit_count() for o in orb)==len(I)
    masks=[0]
    for o in orb:masks += [m|o for m in masks]
    return sorted(masks,key=lambda m:(m.bit_count(),m))


def trial(g):
    I,cost,F=probe(g);N=len(I);P=panels(g,I);tau=min(cost)
    # C[h](U) is min cover size containing U on the current host. All new
    # labels are outside U. After adding support S the update is min(1+C(U),C(U|S)).
    def update(c,s):return [min(1+v,c[u|s]) for u,v in enumerate(c)]
    def readout(c,d):return sum(1<<i for i,v in enumerate(I) if c[v]>=tau+d+1)
    one={s:update(cost,s) for s in I};r1={s:readout(c,1) for s,c in one.items()}
    for i,s in enumerate(I):
        for j,t in enumerate(I):
            assert ((r1[s]>>j)&1)==((s,t) in F)
            if (s,t) in F:assert readout(update(one[s],t),2)==F[s,t]
    languages=set(F.values());p=next(m for m in P if len({m&x for x in languages})==len(languages))
    print('minimum stable terminal panel',p.bit_count(),'of',N,'support masks',[s for i,s in enumerate(I) if p>>i&1])
    # Repeat with exact degrees rather than pass/fail. Demand deterministic
    # next panel values, not just agreement on the number of legal suffixes.
    two={(s,t):update(one[s],t) for s,t in F};found=False
    for m in P:
        probes=[v for i,v in enumerate(I) if m>>i&1]
        def key(c):return tuple(c[v] for v in probes)
        late={};early={}
        for st,c in two.items():
            k=key(c)
            if late.setdefault(k,F[st])!=F[st]:break
        else:
            for s in I:
                k=key(one[s]);nxt=tuple(key(two[s,t]) if (s,t) in two else None for t in I)
                if early.setdefault(k,nxt)!=nxt:break
            else:
                print('minimum stable exact-cost transition panel',len(probes),probes,'states by depth',len(early),len(late));found=True;break
    if not found:print('no exact-cost panel on the 18 supports closes')
    # Is the current panel state enough to update on the same named t?
    # At depth one it must preserve immediate legality AND the state reached.
    for m in P:
        if len({m&x for x in languages})!=len(languages):continue
        d={};ok=True
        for s in I:
            key=r1[s]&m;future=tuple(F.get((s,t),-1) for t in I)
            if key in d and d[key]!=future:ok=False;break
            d[key]=future
        if ok:
            print('minimum stable panel also sufficient at depth one',m.bit_count());return
    for s,t in combinations(I,2):
        if r1[s]!=r1[t]:continue
        for u in I:
            if F.get((s,u))!=F.get((t,u)):
                print('no panel closes: equal full one-step reads',s,t,'next support',u,'result sizes',F[s,u].bit_count(),F[t,u].bit_count());return
    raise AssertionError('missing counterexample')

if __name__=='__main__':
    for g in parents():trial(g)
