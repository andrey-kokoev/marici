"""Core-edge-only test for four short rows. If the rows are all triples their
centers are degree four and pairwise share only the root. Hence the rows
partition the core. Between any two triples there must be a perfect matching;
otherwise their union has an independent four, missed by the other two rows.
Taking six matchings gives a cubic K4 cover. A+I has nullity at least three.
Enumerate deleted matchings among degree-four core sites, not contact rows."""
from ramsey_uniform_miss_rule import parents,levels
from collections import Counter

def match(g,U):
 if not U:yield ();return
 b=U&-U;i=b.bit_length()-1;edges=g[i]&U
 while edges:
    c=edges&-edges;edges^=c
    for m in match(g,U^b^c):yield ((i,c.bit_length()-1),)+m

def nullity(g,p=101):
 n=len(g);a=[[int(i==j or (g[i]>>j)&1) for j in range(n)] for i in range(n)];rank=0
 for j in range(n):
    k=next((i for i in range(rank,n) if a[i][j]),None)
    if k is None:continue
    a[rank],a[k]=a[k],a[rank];row=a[rank];u=pow(row[j],-1,p)
    for i in range(rank+1,n):
        f=a[i][j]*u%p
        if f:a[i]=[(v-f*w)%p for v,w in zip(a[i],row)]
    rank+=1
 return n-rank
if __name__=='__main__':
 for i,g in enumerate(parents(12,levels())):
    U=sum(1<<i for i,r in enumerate(g) if r.bit_count()==4);D=Counter()
    for m in match(g,U):
        b=list(g)
        for v,w in m:b[v]^=1<<w;b[w]^=1<<v
        assert all(x.bit_count()==3 for x in b);D[nullity(b)]+=1
    print(i,sum(r.bit_count() for r in g)//2,sorted(D.items()))
