"""Lower-bound the edge count on 17 (3,6)-legal sites by rooting at a minimum
 degree site. If its degree is 3 or 4 only (3,5) cores on 13 or 12 sites are
needed. Minimize true contacts, allowing nonmaximal and repeated rows. No
(3,6) catalogue. Confirm any attaining assignment directly."""
from itertools import combinations
from collections import Counter
from ramsey_uniform_miss_rule import levels,parents

def minimum(g,d):
 b=len(g);I=[m for m in range(1<<b) if all(not(g[i]&m) for i in range(b) if m>>i&1)];assert max(s.bit_count() for s in I)==4
 # A partner is linked to the root but no other partner; its own degree is >= d.
 R=[m for m in I if m.bit_count()>=d-1];e=sum(x.bit_count() for x in g)//2
 tests={a:[s for s in I if s.bit_count()==6-a] for a in range(2,d+1)}
 bad={a:[sum(1<<i for i,s in enumerate(S) if not s&r) for r in R] for a,S in tests.items()};best=None;arg=None
 def visit(ids,start,contacts):
    nonlocal best,arg
    if best is not None and e+d+contacts+(d-len(ids))*(d-1)>=best:return
    if len(ids)==d:
        rows=[R[i] for i in ids]
        if any(g[v].bit_count()+sum(r>>v&1 for r in rows)<d for v in range(b)):return
        best=e+d+contacts;arg=rows;return
    for j in range(start,len(R)):
        for a,L in bad.items():
            if a>len(ids)+1:continue
            if any(common_miss(L,j,sub) for sub in combinations(ids,a-1)):break
        else:visit(ids+[j],j,contacts+R[j].bit_count())
 def common_miss(L,j,sub):
    x=L[j]
    for i in sub:x&=L[i]
    return x
 visit([],0,0)
 if arg is not None:
    G=tuple(g[i]|sum(1<<(b+j) for j,r in enumerate(arg) if r>>i&1) for i in range(b))+tuple(r|(1<<16) for r in arg)+(((1<<d)-1)<<b,)
    assert sum(x.bit_count() for x in G)==2*best and min(x.bit_count() for x in G)==d
    for k,c in [(3,1),(6,0)]:assert not any(all((G[i]>>j)&1==c for i,j in combinations(t,2)) for t in combinations(range(17),k))
 return best
if __name__=='__main__':
 L=levels();mins=[]
 for d in (3,4):
    values=[minimum(g,d) for g in parents(16-d,L)];print('root degree',d,'core minima',Counter(values),flush=True);mins.extend(x for x in values if x is not None)
 assert min(mins)==40
