"""Bounded joint corner system. Polynomial coefficients modulo a prime.
Only the corner lifts and the replacement are tested for independence.
"""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import comb,prod
from fractions import Fraction
from ramsey_three_stay_zero_face import operator
from ramsey_three_stay_corner_reduction import M,L,R

p=1009

def canon(v):return v%p if p else v
def inv(v):return pow(v,-1,p) if p else Fraction(1,v)

def plus(*pairs):
    q=Counter()
    for k,S in pairs:
        for i,v in S.items():q[i]+=k*v
    return {i:canon(v) for i,v in q.items() if canon(v)}

def feasible(i):return min(i)>=0 and i[2]>=1 and i[1]+i[2]>=2

@lru_cache(None)
def ops():return operator('all')

def forward(P):
    K=Counter()
    for (l,*es),terms in ops().items():
        for idx,v in P.items():
            ex=[a-e for a,e in zip(idx,es)]
            if min(ex)<0 or any(not u and h for u,h in zip(l,ex)):continue
            k=tuple(sum(h for u,h in zip(l,ex) if u==s) for s in (1,2,3));w=(-1)**sum(es)*prod(comb(a,e) for a,e in zip(idx,es))*v
            for j,b in terms.items():
                z=tuple(a+c-1 for a,c in zip(k,j))
                if min(z)>=0:K[z]+=b*w
    return plus((1,K))

def right(K,der=0):
    q=Counter()
    for (a,b,c),v in K.items():
        if c>=der:q[a,b+c-der]+=v*(c if der else 1)
    return q

def left(K,der=0):
    q=Counter()
    for (a,b,c),v in K.items():
        if b>=der:q[a+b-der,c]+=v*(b if der else 1)
    return q

def diff(A,idx):return {(a-(idx==0),b-(idx==1)):v*(a,b)[idx] for (a,b),v in A.items() if (a,b)[idx]}

def lift(S,j,k,poly=None):
    q=Counter()
    for (a,b),v in S.items():
        v0=[0,0,0];v0[j]=a;v0[k]=b
        for i,w in (poly or {(0,0,0):1}).items():
            h=tuple(a+b for a,b in zip(v0,i))
            if min(h)>=0:q[h]+=v*w
    return q

def inverse(K):
    F={(a,b):-v for (a,b,c),v in K.items() if not c};W=plus((1,K),*((1,lift(F,i,j)) for i,j in ((0,1),(0,2),(1,2))))
    A=right(W);src=plus((2,right(W,1)),(-1,diff(A,1)));E=Counter()
    for (a,b),v in src.items():
        w=v*inv(b+3)
        for j in range(b+1):E[a+j,b-j]+=w
    V=plus((1,A),(1,{(a+1,b):v for (a,b),v in E.items()}),(-1,{(a,b+1):v for (a,b),v in E.items()}));V=plus((inv(2),V))
    W=plus((1,W),(-1,lift(V,0,2)),(-1,lift(V,1,2)),(-1,lift(E,0,2,L)),(-1,lift(E,1,2,R)))
    A=left(W);D={k:canon(v*inv(3+k[0])) for k,v in plus((2,left(W,1)),(-1,diff(A,0))).items()};U=plus((1,A),(-1,{(a+1,b):v for (a,b),v in D.items()}));U=plus((inv(2),U));P=plus((1,W),(-1,lift(U,1,2)),(-1,lift(D,1,2,M)))
    return {i:v for i,v in P.items() if feasible(i)}

points=((0,0,1),(0,1,0),(0,1,1),(1,0,0),(1,1,0),(1,1,1))
@lru_cache(None)
def jets1(idx):
    q={}
    for u in points:
        axis=u.index(1);j,k=[i for i in range(3) if i!=axis]
        for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
            if a<=idx[j] and b<=idx[k]:
                v=comb(idx[j],a)*comb(idx[k],b)*u[j]**(idx[j]-a)*u[k]**(idx[k]-b)
                if v:q[u,a,b]=v
    return q

def jets(P):return plus(*((v,jets1(i)) for i,v in P.items()))

def pivot(v,piv):
    while v:
        k=min(v);c=v[k]
        if k not in piv:piv[k]=plus((inv(c),v));return True
        v=plus((1,v),(-c,piv[k]))
    return False

def residual(K):
    P=inverse(K);return {(0,i):v for i,v in plus((1,K),(-1,forward(P))).items()}|{(1,i):v for i,v in jets(P).items()}

def replacement(d):
    k=d-2;q=Counter()
    for j in range(3):
        u,v=[i for i in range(3) if i!=j];key=[0,0,0];key[j]=k;key[u]=key[v]=1;q[tuple(key)]+=3;key[u]=2;key[v]=0;q[tuple(key)]-=2
    return plus((1,q))

def check_response(d):
    from ramsey_three_stay_strip import orders
    from fractions import Fraction
    from math import factorial
    k=d-2;R0=replacement(d);_,words=orders([0,k,1,0,0,0,1,0]);cuts=(1,3,7);x,y,z=cuts
    # Use actual signed coefficients here, not their residues.
    signed={idx:(w if not p or w<=p//2 else w-p) for idx,w in R0.items()}
    ref=sum(v*prod(Fraction(t**len(g),factorial(len(g))) for g,t in zip(word.split('S'),(x,y-x,z-y,-z))) for word,v in words.items());assert ref==(-1)**(d+1)*sum(w*prod((i+1)*t**i for i,t in zip(idx,cuts)) for idx,w in signed.items())


def check(d):
    if d<5 or (p and d+3>=p):raise ValueError('use d>=5 and field characteristic zero or >d+3')
    lifts={};constraints={}
    for a in range(d+1):
        for b in range(d-a+1):
            i=a,b,d-a-b
            if not feasible(i) or i==(0,1,d-1):continue
            if pivot(plus((1,jets1(i))),lifts):assert pivot(residual(forward({i:1})),constraints),(d,i)
    assert len(lifts)<=25
    r=residual(replacement(d))
    while r and min(r) in constraints:
        k=min(r);r=plus((1,r),(-r[k],constraints[k]))
    assert r,d
    return len(lifts),len(constraints)+1,min(r),r[min(r)]

if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser();ap.add_argument('--orders',nargs='+',type=int,default=[8,14,15,18]);ap.add_argument('--rational',action='store_true');args=ap.parse_args()
    if args.rational:p=None
    for d in (5,7,9):check_response(d)
    for n in args.orders:
        d=n-3;h,r,key,value=check(d)
        assert key==(0,(d,0,0)) and value==canon((d-3)*(d+2)*(d+3)*inv(d*d)),('candidate formula failed',n,key,value)
        print('order, corner lifts, joint rank, first replacement residual',n,h,r,key,value,flush=True)
