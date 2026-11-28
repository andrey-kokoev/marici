"""Exact coverage decoder receives only the induced parent in local coordinates."""
from r36_patch_transfer import graphs,Counter,combinations
from functools import reduce
from operator import and_,or_
def predict(a):
 n=len(a);ind=[]
 def visit(p,m):
    ind.append(m)
    while p:
        b=p&-p;p^=b;visit(p&~a[b.bit_length()-1],m|b)
 visit((1<<n)-1,0);F=[s for s in ind if s.bit_count()==5];return [r for r in ind if all(r&q for q in F)],len(ind),len(F)
if __name__=='__main__':
 sizes=Counter();forced=Counter();total=Counter();first={}
 for idx,g in enumerate(graphs()):
    for v in range(17):
        V=[i for i in range(17) if i!=v];mask=lambda bits:sum((bits>>j&1)<<k for k,j in enumerate(V));a=[mask(g[i]) for i in V];L,I,Q=predict(a);red=reduce(and_,L);blue=65535^reduce(or_,L);assert mask(g[v]) in L;sizes[len(L)]+=1;forced[(red.bit_count(),blue.bit_count())]+=1;total.update(red=red.bit_count(),blue=blue.bit_count());first.setdefault(len(L),(idx,v,I,Q,[[V[i] for i in range(16) if r>>i&1] for r in L]))
 print('choices',sizes,'forced',forced,'totals',total,'first unique',first.get(1),'first ambiguous',first[min((k for k in first if k>1),default=1)])
