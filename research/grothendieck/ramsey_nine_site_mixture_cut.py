"""Single nonnegative two-root statistic strictly separates the entire hull
of legal eight-site laws from extendible nine-site laws. Generate the three
local shapes from the empty graph; no nine-site Ramsey threshold as input."""
from fractions import Fraction as Q
from math import comb
from itertools import combinations
from ramsey_r35_root_contacts import cores

def cut(g,n):
    h=len(g);m=sum(x.bit_count() for x in g)//2;w=sum(comb(x.bit_count(),2) for x in g)
    p=Q(m,comb(h,2));q=Q(w,3*comb(h,3));r=Q(comb(m,2)-w,3*comb(h,4))
    d=(n-1)*p;fall2=(n-1)*(n-2)*q
    integer_term=fall2-4*d+6  # (D-2)(D-3)=D(D-1)-4D+6
    contrast=2*(n-2)*(p-q+(n-3)*(q-r))
    return m,integer_term,contrast,integer_term+contrast
if __name__=='__main__':
    result=sorted(cut(g,9) for g in cores().values());print(*result,sep='\n');assert [v for _,_,_,v in result]==[Q(-1,35),Q(-1,14),Q(-18,35)]
    for g in cores().values():
        ds=[r.bit_count() for r in g];_,a,b,_=cut(g,8);assert a==Q(sum((v-2)*(v-3) for v in ds),8) and b==Q(sum((v-w)**2 for v,w in combinations(ds,2)),28)
