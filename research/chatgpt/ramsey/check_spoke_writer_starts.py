"""Replay old-matrix selectors at the marked 16. As a diagnostic only,
supply subsets of the six target rows and check whether a writer can resume.
A supplied row is not counted as a generated row."""
from itertools import combinations, permutations
from collections import Counter
from check_six_spoke_row_origins import h
from check_pivot_preparation import marks,prepare
from check_pivot_reservation_write import charts,write_chart
from check_source_boundary_write import source_step
T=set(range(16,22))
for flip in (False,True):
    g=[q.copy() for q in h];
    if flip:g[2].add(21);g[21].add(2)
    counts=Counter();hits=[]
    for d in range(6):
        for sub in combinations(sorted(T),d):
            W=[*range(16),*sub];n=len(W);src=[{i for i,v in enumerate(W) if v in g[w]} for w in W];ms=list(marks(src));cs=list(charts(src));cand=[]
            if not d:print('marked 16: preparation marks',len(ms),'batch charts',len(cs))
            if len(ms)==1:
                try:_,row,_=prepare(src);cand.append(('prepare',[row]))
                except (AssertionError,ValueError):pass
            if len(cs)==1:
                try:
                    _,m,_=write_chart(src,cs[0]);U=range(1+max(j for i,j in m));cand.append(('batch',[{v for v in U if v!=u and m[tuple(sorted((u,v)))]} for u in U[n:]]))
                except (AssertionError,ValueError):pass
            try:out=source_step(src,earlier=set(range(8)));cand.append(('source',out[n:]))
            except (ValueError,AssertionError) as exc:
                if not d:print('source pivot candidates',[p for p in range(n) if len({len(src[v]-{p}) for v in range(n) if v!=p})==1])
            for name,rows in cand:
                counts[d,name]+=1
                for tail in permutations(sorted(T-set(sub)),len(rows)):
                    order=W+list(tail)
                    if all({j for j,w in enumerate(order) if w in g[v]}==r for v,r in zip(tail,rows)):hits.append((sub,name,tail))
    print('flip',flip,'completed writes by supplied count',counts,'exact additions',hits)
