"""Frozen R35 corner rule tested on every induced marked P3+K2 of the order-17 file."""
from collections import Counter
from itertools import combinations
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'chatgpt/ramsey/pauli-realization-catalogues/r36_17.g6'
def graphs():
 for l in p.read_text().splitlines():
    n=ord(l[0])-63;assert n==17;a=[0]*n;bits=''.join(f'{ord(c)-63:06b}' for c in l[1:]);
    for z,(i,j) in zip(bits,((i,j) for j in range(n) for i in range(j))):
        if z=='1':a[i]|=1<<j;a[j]|=1<<i
    yield a
if __name__=='__main__':
 total=Counter()
 for idx,a in enumerate(graphs()):
    assert not any(a[i]&a[j] for i,j in combinations(range(17),2) if a[i]>>j&1);assert all(any(a[i]>>j&1 for i,j in combinations(t,2)) for t in combinations(range(17),6));C=Counter();ex={}
    for v in range(17):
        for u,w in combinations([i for i in range(17) if a[v]>>i&1],2):
            for x,y in combinations([i for i in range(17) if i not in (v,u,w) and not (a[v]|a[u]|a[w])>>i&1],2):
                if a[x]>>y&1:
                    q=(a[u]&a[w])^(1<<v);k=q.bit_count();C[k]+=1;ex.setdefault(k,(u,v,w,x,y,[i for i in range(17) if q>>i&1]))
    print(idx,sorted(C.items()),ex if idx==0 else '');total.update(C)
 print('total',sorted(total.items()))
