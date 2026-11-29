"""Check five-class sufficient condition (greedy coloring is not necessary)
and an exact counterexample to the order/triangle/independence-only claim."""
import gzip
from collections import Counter
from itertools import combinations as C
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]/'chatgpt/ramsey'
def bits(s):return ''.join(f'{ord(c)-63:06b}' for c in s.strip()[1:])
def indep(b,t):return all(b[j*(j-1)//2+i]=='0' for i,j in C(sorted(t),2))
def family(b,V):return [sum(1<<i for i in t) for t in C(V,5) if indep(b,t)]
def color(F):
 D=[sum(1<<i for i,u in enumerate(F) if not t&u) for t in F];assert all(D)
 G=[sum(1<<i for i,d in enumerate(D) if not d&v) for v in D];col={};left=set(range(len(G)))
 while left:
    forbidden={i:{c for j,c in col.items() if G[i]>>j&1} for i in left};i=max(left,key=lambda i:(len(forbidden[i]),G[i].bit_count(),-i));col[i]=next(c for c in range(len(G)) if c not in forbidden[i]);left.remove(i)
 assert all(D[i]&D[j] for i,j in C(col,2) if col[i]==col[j]);return max(col.values())+1
if __name__=='__main__':
 counts=Counter();five=[]
 for i,s in enumerate(gzip.open(ROOT/'r36_16.g6.gz','rt'),1):
    b=bits(s)[:120]
    if b.count('1')==33:
        k=color(family(b,range(16)));counts[k]+=1
        if k<=5:five.append(i)
 print(counts,five)
 b=bits('P@oGQA?`ACcdCtDYC]Ah?goC');V=sorted(set(range(17))-{5});F=family(b,V);t=sum(1<<i for i in [4,9,11,13,15]);assert t in F and all(t&s for s in F) and len(F)==62 and not any(indep(b,a) for a in C(V,6));assert all(any(indep(b,p) for p in C(a,2)) for a in C(V,3));assert sum(not indep(b,p) for p in C(V,2))==35;print('35-edge counterexample: L6=0')
