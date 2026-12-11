"""Resolve the eight-label two-layer tie by parent incidence moments, not finished graphs.
Nonempty products of the old triple failures are evaluated by intersecting support masks.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import comb
from ramsey_summed_layer_probe import data
from ramsey_graded_twin_kernel import direct


def explain(g):
    I,a,*_=data(g);assert a==4;allrows=(1<<len(I))-1;M=[x for x in I if x.bit_count()==4];C=[x for x in I if x.bit_count()==3]
    avoid=lambda x:sum(1<<i for i,s in enumerate(I) if not s&x)
    neg=[sum(1<<j for j,t in enumerate(I) if all((s|t)&x for x in M)) for s in I];pos=[avoid(s) for s in I];univ=[allrows]*len(I)
    def tr(d,A,B,C):
        z=0
        for i,row in enumerate(A):
            if not d>>i&1:continue
            t=row&d
            while t:
                b=t&-t;t-=b;z+=(d&B[i]&C[b.bit_length()-1]).bit_count()
        return z
    @lru_cache(None)
    def mass(u):return tr(avoid(u),neg,neg,neg)
    moments=[]
    for k in range(len(C)+1):
        v=0
        for X in combinations(C,k):
            u=0
            for x in X:u|=x
            v+=mass(u)
        if not v:break
        moments.append(v)
    cap=[sum((-1)**k*x for k,x in enumerate(moments)),tr(allrows,pos,neg,neg),tr(allrows,pos,pos,neg)]
    totals=[len(I)**3,len(I)*sum(r.bit_count() for r in pos),sum(r.bit_count()**2 for r in pos)]
    assert len(M)==2 and M[0]&M[1]==0
    high=avoid(M[0]).bit_count()**3+avoid(M[1]).bit_count()**3-avoid(M[0]|M[1]).bit_count()**3
    expected=[0,sum(x*w for x,w in zip(cap,[1,3,3])),0,high];expected[2]=sum(x*w for x,w in zip(totals,[1,3,3]))-sum(expected)
    out=direct(g);check=[sum(v for (d,m,p),v in out.items() if d==3 and p.count('1')==k) for k in range(4)];assert expected==check
    print('overlap moments',moments,'grade <=5 per pattern',cap,'total per pattern',totals,'third grades',check,flush=True)

if __name__=='__main__':
    for g in [(48,12,194,194,193,193,60,60),(130,65,176,176,76,76,178,77)]:explain(g)
