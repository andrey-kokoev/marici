"""Recover all unordered four-port fillings using only a 17-vertex core graph6 string."""
import json
from pathlib import Path
from functools import lru_cache
from itertools import product, combinations
from collections import Counter
import igraph as ig


def recover(code):
    n=ord(code[0])-63
    bits=((ord(c)-63)>>k&1 for c in code[1:] for k in range(5,-1,-1))
    edges=[(i,j) for j in range(n) for i in range(j) if next(bits)]
    adj=[0]*n
    for i,j in edges:adj[i]|=1<<j;adj[j]|=1<<i
    ss=[0]
    for i,a in enumerate(adj):ss += [s|1<<i for s in ss if not s&a]
    maximal=[s for s in ss if all(s>>i&1 or s&a for i,a in enumerate(adj))]
    # alpha of any residual, used for every subgroup of jointly missing ports.
    alpha=bytearray(1<<n)
    for m in range(1,1<<n):
        v=m&-m;i=v.bit_length()-1
        alpha[m]=max(alpha[m^v],1+alpha[(m^v)&~adj[i]])
    full=(1<<n)-1
    @lru_cache(None)
    def allowed(*ports):
        union=0
        for p in ports:union|=p
        return alpha[full^union]+len(ports)<=6
    def add(old,p):
        return all(allowed(*sub,p) for k in range(len(old)+1) for sub in combinations(old,k))
    def grow(old,start):
        if len(old)==4:yield old;return
        for j in range(start,len(maximal)):
            p=maximal[j]
            if add(old,p):yield from grow(old+(p,),j)
    M=list(grow((),0)); allrows=set();fifth=False
    for m in M:
        fifth |= any(add(m,p) for p in maximal)
        options=[[s for s in ss if s&p==s and add(m[:i]+m[i+1:],s)] for i,p in enumerate(m)]
        for r in product(*options):
            if all(allowed(*sub) for k in range(2,5) for sub in combinations(r,k)):allrows.add(tuple(sorted(r)))
    aut=ig.Graph(n,edges).get_automorphisms_vf2()
    def orbit(r):return {tuple(sorted(sum(1<<f[i] for i in range(n) if p>>i&1) for p in r)) for f in aut}
    print('independent sets/maximal',len(ss),len(maximal),'maximal fillings',len(M),'all fillings',len(allrows),'five possible',fifth,'symmetries',len(aut),'orbit sizes',Counter(map(len,{frozenset(orbit(r)) for r in allrows})))
    print('support sizes over unordered fillings',Counter(tuple(sorted(p.bit_count() for p in r)) for r in allrows))
    return allrows,orbit

if __name__=='__main__':
    src=json.loads((Path(__file__).resolve().parents[2]/'voevodsky/results/ramsey_37_root_glue.json').read_text())
    rows,orb=recover(src['core_g6'])
    known=tuple(sorted(sum(1<<(i-5) for i in p) for p in src['witness']['cross_plus']))
    print('stored orbit recovered',orb(known)<=rows)
    for r in sorted(rows-orb(known))[:1]:print('alternative',[[i+5 for i in range(17) if p>>i&1] for p in r])
