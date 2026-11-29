"""Audit the three-pair interface rule without fitting a boundary to a weight.
For each support surviving the private-pair sieve, choose a smallest boundary
of <=3 pairs such that no connected piece has >2/3 of its triangles. Search
only shared pairs: deleting a private incidence cannot separate triangles.
Compare the product calculation with the independent unlabeled deletion deck."""
from collections import Counter
from itertools import combinations
from functools import reduce
from operator import or_
from math import prod
from ramsey_zero_union_sieve import sieve
from ramsey_unlabeled_union_transform import solve

def bits(x):
 while x:
    b=x&-x;yield b;x-=b

def split(T):
    if len(T)<2:return None
    touch={p:sum(1<<i for i,t in enumerate(T) if p&t) for p in bits(reduce(or_,T,0))};shared=[p for p,v in touch.items() if v.bit_count()>1];links=[[(p,touch[p]) for p in bits(t) if touch[p].bit_count()>1] for t in T]
    for b in range(4):
        for coords in combinations(shared,b):
            B=sum(coords);todo=(1<<len(T))-1;parts=[]
            while todo:
                front=todo&-todo;part=front;todo^=front
                while front:
                    v=front&-front;front^=v
                    for p,others in links[v.bit_length()-1]:
                        if B&p:continue
                        new=todo&others;part|=new;front|=new;todo^=new
                    if 3*part.bit_count()>2*len(T):break
                if 3*part.bit_count()>2*len(T):break
                parts.append([T[v.bit_length()-1] for v in bits(part)])
            else:return B,parts
    return None

def table(terms,B):
    need=reduce(or_,terms,0)&~B;weights={0:1}
    for t in terms:
        new=Counter(weights)
        for u,w in weights.items():new[u|t]-=w
        weights={u:w for u,w in new.items() if w}
    return {s:sum(w for u,w in weights.items() if u&need==need and not u&B&~s) for s in subs(B)}

def subs(B):
    s=B
    while True:
        yield s
        if not s:break
        s=(s-1)&B

def audit(P,orbits,weights):
    n=1+max(P[-1]);cl=[sum(1<<P.index(e) for e in combinations(t,2)) for t in combinations(range(n),3)];stats=Counter();how=Counter();hard=[]
    for G,w in weights.items():
        if sieve(G,cl)!='survives':continue
        T=[t for t in cl if G&t==t];cut=split(T)
        if cut is None:
            stats[bool(w),'none']+=1
            if not w:hard.append((len(T),G.bit_count()))
            continue
        B,parts=cut;tabs=[table(part,B) for part in parts];out=[(-1)**((B^s).bit_count())*prod(tab[s] for tab in tabs) for s in subs(B)];assert sum(out)==w
        stats[bool(w),B.bit_count()]+=1
        if not w:how['all products zero' if not any(out) else 'boundary terms cancel']+=1
    print('zero/nonzero by min boundary:',stats,'zero mechanisms',how,'uncut zero (triangles,edges)',sorted(hard))
if __name__=='__main__':solve(7,3,4,audit)
