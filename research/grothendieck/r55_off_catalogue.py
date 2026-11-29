"""Exact lazy SAT for arbitrary completions of an induced core; no cyclic constraint.
Every rejected model supplies a concrete uniform triple and five common sites.
A blocking clause changes at least one of the 18 specified pairs of this witness.
"""
from itertools import combinations
from pathlib import Path
from collections import Counter
from pysat.solvers import Glucose4

def decode(line):
    n=ord(line[0])-63;a=[0]*n
    for bit,(i,j) in zip(''.join(f'{ord(c)-63:06b}' for c in line[1:]),((i,j) for j in range(n) for i in range(j))):
        if bit=='1':a[i]|=1<<j;a[j]|=1<<i
    return a

def triples(a):
    full=(1<<len(a))-1
    for bit in (0,1):
        N=a if bit else [full^v^(1<<i) for i,v in enumerate(a)]
        for i in range(len(a)):
            for j in sites(N[i] & ~((2<<i)-1)):
                common=N[i]&N[j]
                for k in sites(common & ~((2<<j)-1)):
                    yield bit,(i,j,k),common&N[k]

def sites(m):
    while m:
        b=m&-m;yield b.bit_length()-1;m-=b

def solve(core,n,force=()):
    m=len(core);v={(i,j):k for k,(i,j) in enumerate(((i,j) for j in range(m,n) for i in range(j)),1)}
    rounds=0
    with Glucose4() as s:
        for i in v.values():s.add_clause([i,-i])
        for t in force:s.add_clause([v[t]])
        for bit,t,c in triples(core):
            assert c.bit_count()<=4
            if c.bit_count()==4:
                for j in range(m,n):s.add_clause([(-1 if bit else 1)*v[i,j] for i in t])
        while s.solve():
            model=set(s.get_model());a=core.copy()+[0]*(n-m)
            for (i,j),k in v.items():
                if k in model:a[i]|=1<<j;a[j]|=1<<i
            violations=0
            for bit,t,c in triples(a):
                if c.bit_count()<=4:continue
                page=list(sites(c))[:5];pairs=[*combinations(t,2),*(tuple(sorted((i,j))) for i in t for j in page)]
                s.add_clause([(-1 if bit else 1)*v[e] for e in pairs if e in v]);violations+=1
            if not violations:return a,rounds
            rounds+=1
    return None,rounds

def induced(a,V):return [sum(1<<k for k,j in enumerate(V) if a[i]>>j&1) for i in V]
if __name__=='__main__':
    a=decode(Path(__file__).with_name('r55_42some.g6').read_text().splitlines()[0]);
    for m in (41,40,39,38):
        g=induced(a,range(m));w,r=solve(g,45);assert w is None;print('prefix',m,'target 45',bool(w),'refinement rounds',r,flush=True)
    a[2]^=1<<10;a[10]^=1<<2
    five=(2,10,20,21,22);assert all(a[i]>>j&1 for i,j in combinations(five,2));assert max(c.bit_count() for _,_,c in triples(a))==4
    w,r=solve(a,43);assert w is None;print('off-catalogue 42 to 43',bool(w),r)
    core=induced(a,range(38));w,r=solve(core,43);assert w is None;print('off-catalogue 38 to 43',bool(w),r)
