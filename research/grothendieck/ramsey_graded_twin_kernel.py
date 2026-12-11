"""All stay/increase paths of length <=3, by the named new-pair signs.
Mask bits: 01,02,12 (1 is positive). No negative-set cutoff in either route.
"""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import comb,prod
from ramsey_three_cover_levels import parents


def kernel(size,edges):
    independent=[tuple(i for i in range(len(size)) if m>>i&1) for m in range(1<<len(size)) if all(not(m>>i&1 and m>>j&1) for i,j in edges)]
    def grade(c,newsets):
        best=0
        for J in newsets:
            w=[sum(n for m,n in enumerate(row) if not m&J) for row in c]
            best=max(best,J.bit_count()+max(sum(w[i] for i in P) for P in independent))
        return best
    out=Counter()
    def visit(c,d,Q,ns,a,path,mass):
        b=1<<d;cells=[(i,m,k) for i,row in enumerate(c) for m,k in enumerate(row) if k]
        for v in ns: # old-new-label neighbors among preceding new labels must be independent
            newsets=ns+[J|b for J in ns if not v&J];mask=Q|(v<<(d*(d-1)//2))
            for xs in product(*(range(1 if m&v else k+1) for i,m,k in cells)):
                used={i for (i,m,k),x in zip(cells,xs) if x}
                if any(i in used and j in used for i,j in edges):continue
                t=[[0]*(2*b) for _ in c];mult=mass
                for (i,m,k),x in zip(cells,xs):t[i][m]=k-x;t[i][m+b]=x;mult*=comb(k,x)
                aa=grade(t,newsets);delta=aa-a;assert delta in [0,1];p=path+str(delta);out[d+1,mask,p]+=mult
                if d+1<3:visit(t,d+1,mask,newsets,aa,p,mult)
    start=[[n] for n in size];visit(start,0,0,[0],grade(start,[0]),'',1);return out


def direct(g):
    n=len(g);ind=[0]
    for i,v in enumerate(g):ind += [s|(1<<i) for s in ind if not s&v]
    out=Counter()
    def visit(I,d,q,path):
        mx=max(x.bit_count() for x in I);M=[x for x in I if x.bit_count()==mx]
        for s in I:
            p=path+str(int(any(not x&s for x in M)));mask=q|((s>>n)<<(d*(d-1)//2));out[d+1,mask,p]+=1
            if d+1<3:visit(I+[x|(1<<(n+d)) for x in I if not x&s],d+1,mask,p)
    visit(ind,0,0,'');return out

if __name__=='__main__':
    import csv
    from pathlib import Path
    import sys
    data=[]
    for name,g,(sz,E) in zip('AB',parents(),[((3,2,1),[(0,1)]),((2,1,2,1),[(0,1),(1,2),(2,3)])]):
        pred=kernel(sz,E);assert pred==direct(g)
        for d in (2,3):
            for q in range(1<<(d*(d-1)//2)):
                row=[pred[d,q,format(i,f'0{d}b')] for i in range(1<<d)]
                data.extend((name,d,q,format(i,f'0{d}b'),x) for i,x in enumerate(row));print(name,d,q,row)
    if '--csv' in sys.argv:
        with Path(__file__).with_suffix('.csv').open('w',newline='') as f:
            w=csv.writer(f);w.writerow(('parent','additions','positive_pair_mask','gain_bits','labeled_count'));w.writerows(data)
