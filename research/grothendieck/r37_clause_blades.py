"""Path-free clause exterior product. Factor its rank check over the independent clause spaces. Direct integer wedge test for a complete ordered circuit in each local dimension used."""
from itertools import combinations
from math import comb

def times_vector(x,v):
 out={}
 for m,a in x.items():
    for j,b in v.items():
        if m>>j&1:continue
        k=m|1<<j;out[k]=out.get(k,0)+a*b*(-1)**((m>>(j+1)).bit_count()%2)
 return {k:a for k,a in out.items() if a}
def check_circuit(r):
 V=[{i:1} for i in range(r-1)]+[{i:-1 for i in range(r-1)}];
 for omit in [None,*range(r)]:
    x={0:1}
    for i,v in enumerate(V):
        if omit!=i:x=times_vector(x,v)
    assert bool(x)==(omit is not None)
def first_zero(a):
 # A clause contributes a rank defect iff all its literal vectors are present.
 for r,bad in ((3,True),(7,False)):
    for q in combinations(range(len(a)),r):
        if all(bool(a[i]>>j&1)==bad for i,j in combinations(q,2)):return r,q
 return None
if __name__=='__main__':
 from r37_seam_blade_holdout import graph,grow,reader,panel
 for r in (2,3,21):check_circuit(r)
 rows=((0,6,8),(3,6,8),(2,5),(0,3,6),(1,5,8));read=reader(rows);count=0
 for c in (640,514):
    for g,m in panel:
        a=graph(10,[(*s,g) if i in m else s for i,s in enumerate(grow(rows,g))],c);z=first_zero(a);assert (z is None)==read(c,g,m);count+=1
        if (g,m)==(3,(0,4)):print(c,'first zero block',z)
 print('verdicts',count,'ambient dimension with opposite-verdict blocks',comb(15,2)+2*comb(15,3)+20*comb(15,7))
