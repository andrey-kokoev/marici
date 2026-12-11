"""Allow either sign at the specified ring distances; other pairs retain Exoo's marks.
Keep the labeled spoke 13 and select 24 positions. Optionally demand a legal full 42.
Optionally bound the number of changes relative to the original Exoo graph.
"""
from itertools import combinations as K
from pysat.solvers import Solver
from pysat.card import CardEnc
from check_spoke_to_exoo42 import CHART,FIRST,REPAIR

V=tuple(range(1,43))
def d(e):i,j=e;return min(j-i,43-j+i)
def cliques(g,k):
    def extend(q,s):
        if len(q)==k:yield q;return
        while s.bit_count()+len(q)>=k:
            v=(s&-s).bit_length()-1;s-=1<<v;yield from extend(q+(v,),s&g[v])
    yield from extend((),sum(1<<v for v in V))

def trial(ds,full,limit=None,cap=300000,diag=False,keep_spoke=True):
    edges=list(K(V,2));F={e for e in edges if d(e) in FIRST};X={e:43+i for i,e in enumerate(e for e in edges if d(e) in ds)};old=set(CHART) if keep_spoke else set();C=[[v] for v in sorted(old)]
    if diag:C.extend([[v] for v in (4,24,30,33,42)])
    baseline_blue=(set(edges)-F)|REPAIR
    diagvs=set(CHART[:8])|{4,24,30,33,42}
    C.extend([[i if e in baseline_blue else -i] for e,i in X.items() if set(e)<=old or diag and set(e)<=diagvs]);a=max(X.values());s=CardEnc.equals(V,24,top_id=a);C.extend(s.clauses);a=s.nv
    if limit is not None:
        s=CardEnc.atmost([(-i if e in baseline_blue else i) for e,i in X.items()],limit,top_id=a);C.extend(s.clauses)
    def graph(E):return {v:sum(1<<w for w in V if w!=v and tuple(sorted((v,w))) in E) for v in V}
    # Distances outside ds retain the Exoo mark, including prior repairs.
    R=graph((F-REPAIR)|X.keys());B=graph(baseline_blue|X.keys())
    for q in cliques(R,4):C.append([-v for v in q]+[X[e] for e in K(q,2) if e in X])
    for q in cliques(B,5):C.append(([] if full else [-v for v in q])+[-X[e] for e in K(q,2) if e in X])
    if full:
        for q in cliques(R,5):C.append([X[e] for e in K(q,2) if e in X])
    with Solver(name='cadical195',bootstrap_with=C) as s:
        s.conf_budget(cap);z=s.solve_limited();print('ds',sorted(ds),'42',full,'diag',diag,'limit',limit,z,s.accum_stats()['conflicts'],flush=True)
        if not z:return z
        M=set(s.get_model());sel=[v for v in V if v in M];blue=(baseline_blue-X.keys())|{e for e,i in X.items() if i in M};H=set(edges)-blue
        relevant=set(edges) if full else set(K(sel,2))
        print('first to second',sorted((blue-baseline_blue)&relevant),'second to first',sorted((baseline_blue-blue)&relevant),'selected',sel,flush=True)
        for vs,k,b in [(sel,4,True),(sel,5,False)]+([(V,5,True),(V,5,False)] if full else []):assert all(any((e in H)!=b for e in K(q,2)) for q in K(vs,k))
        return z

if __name__=='__main__':
    import sys
    trial(set(map(int,sys.argv[4:])),bool(int(sys.argv[1])),None if sys.argv[2]=='any' else int(sys.argv[2]),diag=bool(int(sys.argv[3])))
