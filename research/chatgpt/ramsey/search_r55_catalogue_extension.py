"""Search graph6 order-42 controls for a legal 43, by appending one row
or replacing one vertex by two. Both signs between newcomers are allowed.
No assumption on the links of either new vertex. Shard by line if desired.
"""
from itertools import combinations_with_replacement
from pathlib import Path
from collections import Counter
from pysat.solvers import Solver
from check_diagonal_double_twice import bad_cliques
from check_turn_above_40 import rows

DATA=Path(__file__).resolve().parents[2]/'grothendieck'/'r55_42some.g6'

def read6(line):
    n=ord(line[0])-63;assert n==42
    g=[set() for _ in range(n)]
    for k,(i,j) in enumerate((i,j) for j in range(n) for i in range(j)):
        if (ord(line[1+k//6])-63)>>(5-k%6)&1:g[i].add(j);g[j].add(i)
    return g

def report(g,drop,rs,color,idx):
    vs=[i for i in range(42) if i!=drop];h=[{k for k,v in enumerate(vs) if v in g[u]} for u in vs]
    for a,r in enumerate(rs):
        n=len(h);row={k for k,v in enumerate(vs) if r>>v&1}
        if a and color:row.add(n-1)
        for k in row:h[k].add(n)
        h.append(row)
    assert len(h)==43 and next(bad_cliques(h,5),None) is None
    print('VERIFIED 43',idx,drop,[sorted(q) for q in h],flush=True)

def scan(idx,g,replace):
    assert next(bad_cliques(g,5),None) is None
    C=rows(g);full=(1<<42)-1
    with Solver(name='cadical195',bootstrap_with=C) as s:
        if s.solve():report(g,None,[sum(1<<i for i in range(42) if s.get_model()[i]>0)],False,idx);return True,0
    if not replace:return False,0
    tris=[[],[]];count=0
    for q in bad_cliques(g,3):tris[q[1] in g[q[0]]].append(sum(1<<i for i in q))
    for d in range(42):
        bit=1<<d;l=d+1;R=[]
        with Solver(name='cadical195',bootstrap_with=[c for c in C if l not in c and -l not in c]+[[-l]]) as s:
            while s.solve():
                m=s.get_model();R.append(sum(1<<(x-1) for x in m if x>0));s.add_clause([-x for x in m]);
        count+=len(R)
        for r,t in combinations_with_replacement(R,2):
            for b,common in [(True,r&t),(False,full&~(r|t|bit))]:
                if not any(common&q==q for q in tris[b]):report(g,d,[r,t],b,idx);return True,count
    return False,count

if __name__=='__main__':
    import sys,time
    lines=DATA.read_text().splitlines();lo,hi=map(int,sys.argv[1:3]);t=time.monotonic();total=0
    for i in range(lo,hi):
        ok,count=scan(i,read6(lines[i]),'--replace' in sys.argv);total+=count
        if ok:break
    else:print('No 43; lines',lo,hi,'direct trials',hi-lo,'replacement cores',(hi-lo)*42 if '--replace' in sys.argv else 0,'candidate rows',total,'seconds',round(time.monotonic()-t,1))
