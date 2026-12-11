"""Check the projected two-cut multipliers used in the constant-size corner bound.
Also compare the resulting polynomial with independent order counts on a
signed template family that has zero corner jets but nontrivial face traces.
"""
from collections import Counter
from math import prod
from ramsey_three_stay_zero_face import operator,mul
from ramsey_three_stay_interior import density

def clean(p):return {k:v for k,v in p.items() if v}

def modes():
    raw={k:v for m in ('zero','left','right') for k,v in operator(m).items()}
    ans={}
    for (L,a,b,c),p in raw.items():
        missing=next(i for i in range(3) if i+1 not in L)
        ans[L,a,b,c]={tuple(i-1 for i in k):(-1)**(a+b+c)*v for k,v in p.items() if k[missing]}
    return ans

M={(1,0,0):2,(2,-1,0):-1}
L={(1,1,-1):1,(1,0,0):-2,(0,2,-1):-1,(0,1,0):2}
R={(3,-1,-1):1,(2,0,-1):-1,(2,-1,0):-2,(1,1,-1):-1,(1,0,0):4}


def main():
    coeff=modes();c0={(0,0,0):-1};base=[(0,1,2),(0,1,3),(0,2,3),(1,1,2),(1,1,3),(1,2,2)]
    assert coeff=={**{(l,0,0,0):c0 for l in base},((2,2,3),0,1,0):M,((1,3,3),0,0,1):L,((2,3,3),0,0,1):R}
    # Each term of J vanishes when each coordinate is zero or one.
    J={(2,1,0):1,(1,2,0):-1,(0,2,1):2,(0,1,2):-2,(1,0,2):4,(2,0,1):-4}
    P=mul({(0,0,2):1},mul(J,mul(J,J)));K=Counter(P);d=11
    for (l,a,b,c),f in coeff.items():
        trace=Counter()
        for idx,v in P.items():
            q=[0,0,0];w=v
            for i,(cut,e) in enumerate(zip(l,(a,b,c))):
                power=idx[i]-e
                if power<0 or (not cut and power):w=0;break
                if e:w*=idx[i]
                if cut:q[cut-1]+=power
            trace[tuple(q)]+=w
        K.update(mul(f,clean(trace)))
    K=clean(K);assert all(min(q)>=0 for q in K)
    for cuts in ((1,3,7),(2,4,5),(3,5,11)):
        actual=sum(v*density(*k,cuts) for k,v in P.items());expected=(-1)**(d+1)*sum(v*prod((k+1)*t**k for k,t in zip(idx,cuts)) for idx,v in K.items());assert actual==expected
    print('nine polynomial multipliers verified; independent mixed-face density checks passed')

if __name__=='__main__':main()
