"""Threshold-free extension equivalence. Seek a legal extension of G that H rejects on the full marked witness. New pairs are all false for independent-seven probes. Differing triangles need only a single new site. No catalogue or R(3,7) bound used by the comparator."""
from itertools import combinations
from pysat.solvers import Glucose4
from r37_future_equivalence import independent_sets,decode,induce,SRC

def idx(m):return [j for j in range(m.bit_length()) if m>>j&1]
def distinguish(g,h,m):
 n=len(g);I=independent_sets(g);J=independent_sets(h);assert all(x.bit_count()<=6 for x in I+J);var=lambda a,i:1+a*n+i
 E=lambda a:{(i,j) for i,j in combinations(range(n),2) if a[i]>>j&1};G,H=E(g),E(h)
 assert all(not(a[i]&a[j]) for a,es in ((g,G),(h,H)) for i,j in es)
 diff=[x for x in set(J)-set(I) if x.bit_count()==7-m];tris=sorted(H-G) if m==1 else []
 if not diff and not tris:return None
 with Glucose4() as z:
    for a in range(m):
        for i,j in G:z.add_clause([-var(a,i),-var(a,j)])
    for r in range(1,m+1):
        S=[idx(x) for x in I if x.bit_count()==7-r]
        for T in combinations(range(m),r):
            for s in S:z.add_clause([var(a,i) for a in T for i in s])
    for kind,w,assume in [('triangle',e,[var(0,i) for i in e]) for e in tris]+[('seven',idx(x),[-var(a,i) for a in range(m) for i in idx(x)]) for x in sorted(diff)]:
        if z.solve(assumptions=assume):
            vals=set(z.get_model());return kind,w,[[i for i in range(n) if var(a,i) in vals] for a in range(m)]
    return None

def compare(g,h):
 for m in range(1,6):
    for lab,a,b in [('G legal',g,h),('H legal',h,g)]:
        w=distinguish(a,b,m)
        if w:return m,lab,w
 return 'equivalent'
if __name__=='__main__':
 a=decode(SRC.read_text().splitlines()[0]);
 for d,e in [((0,3),(1,2)),((0,14),(9,20))]:
    V=[i for i in range(22) if i not in d];g=induce(a,V);h=g.copy();i,j=map(V.index,e);h[i]^=1<<j;h[j]^=1<<i;res=compare(g,h);print(d,e,res);assert res=='equivalent' if d==(0,3) else res[0]==2
