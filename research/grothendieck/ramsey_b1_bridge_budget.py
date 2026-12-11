"""B1 comparison: bound the arms left after one bridge, using only named five-sets.
Floating pivots suggest weights; only exact nonnegative integer checks certify bounds.
"""
from fractions import Fraction
from itertools import product
from functools import reduce
from math import gcd,lcm
from ramsey_three_seven_stem_transfer import inds
from pathlib import Path
import json

def weights(F,T):
    n,m=len(F),len(T);basis=list(range(n,n+m))
    A=[[float(not s&t) for s in F]+[float(i==j) for j in range(m)]+[1.] for i,t in enumerate(T)]+[[-1.]*n+[0.]*(m+1)]
    for _ in range(2000):
        j=min(range(n+m),key=A[-1].__getitem__)
        if A[-1][j]>-1e-8:break
        i=min((i for i in range(m) if A[i][j]>1e-8),key=lambda i:(round(A[i][-1]/A[i][j],8),basis[i]))
        a=[v/A[i][j] for v in A[i]]
        A=[a if k==i else ([v-row[j]*w for v,w in zip(row,a)] if abs(row[j])>1e-9 else row) for k,row in enumerate(A)];basis[i]=j
    w=[Fraction(v).limit_denominator(1000) for v in A[-1][n:-1]];den=lcm(*(q.denominator for q in w));z=[int(v*den) for v in w];assert min(z)>=0
    d=reduce(gcd,z);return {t:v//d for t,v in zip(T,z) if v}

def test(b,x):
    N=json.loads(Path(__file__).with_name('ramsey_bound_six_four_arms.json').read_text())['cores']['B1']['masks'];e=1|1<<b;N[0]^=1<<b;N[b]^=1
    all_t=inds(N,((1<<17)-1)^(1<<x));T=[s for s in all_t if s.bit_count()==5];F=[s for s in all_t if not any(t!=s and s&t==s for t in all_t)]
    eligible=[]
    for B in F:
        if B&e!=e:continue
        ordinary=[s for s in F if all((s|B)&t for t in T)];z=weights(ordinary,[t for t in T if B&t]);W=sum(z.values());cost=min(sum(v for t,v in z.items() if not t&s) for s in ordinary)
        assert cost>0
        print(b,tuple(i for i in range(17) if B>>i&1),W,cost)
        if W>=4*cost:eligible.append(B)
        if W==4 and len(z)==4:
            groups=[[s for s in ordinary if s&e!=e and [t for t in z if not t&s]==[u]] for u in z]
            witness=next((ss for ss in product(*groups) if all(t.bit_count()+sum(not t&s for s in (B,)+ss)<=6 for t in all_t)),None)
            labels=lambda s:tuple(i for i in range(17) if s>>i&1)
            print('  demands',list(map(labels,z)),'group sizes',list(map(len,groups)),'finish',witness and list(map(labels,witness)))
    return eligible
if __name__=='__main__':
    assert not test(8,5);assert len(test(4,15))==7
