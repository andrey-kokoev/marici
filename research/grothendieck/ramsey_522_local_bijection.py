"""Match two root families by Hamming distance on the 15 NONROOT pairs.
Run: uv run --with scipy python ramsey_522_local_bijection.py
The CSV witness uses bit i for the ith pair of 1..6 in lexicographic order.
"""
import csv
from collections import Counter
from itertools import combinations
from pathlib import Path
import numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching

pairs=list(combinations(range(6),2)); rootrows=(3,7,56)
src=[];dst=[]
for mask in range(1<<15):
    adj=[0]*6
    for j,(a,b) in enumerate(pairs):
        if mask>>j&1:adj[a]|=1<<b;adj[b]|=1<<a
    if any(adj[a]>>b&1 and adj[a]&adj[b] for a,b in pairs):continue
    ind=[0]
    for i,v in enumerate(adj):ind += [s|1<<i for s in ind if not s&v]
    if any(s.bit_count()==4 for s in ind):continue
    for row in rootrows:
        if row in ind and all(s&row for s in ind if s.bit_count()==3):
            if row==3:src.append(mask)
            else:dst.append((mask,row))

def swap(m,a,b):
    p=list(range(6));p[a],p[b]=p[b],p[a];return sum(1<<pairs.index(tuple(sorted((p[i],p[j])))) for k,(i,j) in enumerate(pairs) if m>>k&1)
for a,b in [(0,1),(3,4)]:print('swap',a+1,b+1,'fixed sources,targets',sum(swap(s,a,b)==s for s in src),sum(swap(t,a,b)==t for t,r in dst))
D=np.array([[(s^t).bit_count() for t,r in dst] for s in src]);n=len(src)
for radius in range(16):
    legal=D<=radius
    match=maximum_bipartite_matching(csr_matrix(legal),perm_type='column');m=int((match!=-1).sum());print('radius',radius,'matched',m)
    if m==n==len(dst):break
else:raise ValueError('no bijection')
# Among minimum-radius bijections, first maximize unchanged cores, then minimize edits.
C=np.where(legal,(D!=0)*(16*n+1)+D,(16*n+2)*n+100*n)
i,j=linear_sum_assignment(C);assert max(D[i,j])<=radius and len(set(j))==len(dst)==len(src)==len(i)
print('edits',Counter(int(x) for x in D[i,j]));print('distance to nearest target',Counter(int(x) for x in D.min(axis=1)))
with Path(__file__).with_suffix('.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['source_old_pairs','target_old_pairs','target_root_neighbors','changed_old_pairs']);w.writerows((src[a],dst[b][0],('123' if dst[b][1]==7 else '456'),int(D[a,b])) for a,b in zip(i,j))
