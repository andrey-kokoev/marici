"""Exact uniform-fiber obstruction for binary linear readings of the 21 pair marks.
uv run --with numpy python ramsey_227_parity_features.py
Bit order: (0,1),(0,2),(1,2), ... . Walsh coefficient = even count minus odd count.
"""
import numpy as np
from itertools import combinations
from math import gcd
edges=list(combinations(range(7),2));edges.sort(key=lambda p:p[1]);bit={e:1<<j for j,e in enumerate(edges)}
w=np.zeros(1<<21,dtype=np.int32)
def visit(n,m,ind):
    if n==7:
        if any(t.bit_count()==4 for t in ind):w[m]=1
        return
    for s in ind:
        ext=[t|(1<<n) for t in ind if not s&t]
        if any(t.bit_count()>4 for t in ext):continue
        visit(n+1,m+sum(bit[i,n] for i in range(n) if s>>i&1),ind+ext)
visit(0,0,[0]);N=int(w.sum());assert N==100107
for i in range(21):
    h=1<<i;v=w.reshape(-1,2*h);a=v[:,:h].copy();b=v[:,h:];v[:,:h]=a+b;b[:]=a-b
odd=(N-w)//2;assert w[0]==N and odd[1]==33350 and gcd(N,int(odd[1]))==1
cand=np.flatnonzero((odd[1:]%441)==0)+1
from collections import Counter
print('nonempty parity masks with both counts divisible by 441:',len(cand));print('by number of pairs:',Counter(int(x).bit_count() for x in cand));print('by odd count:',Counter(map(int,odd[cand])));print('examples:',[(int(x),int(odd[x])) for x in cand[:8]])
