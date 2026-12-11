"""Exact all-order certificate for the endpoint seed of the two normal derivatives."""
from itertools import product
from collections import Counter
from fractions import Fraction as F
from math import comb,prod,gcd,lcm
from functools import lru_cache
from ramsey_four_stay_split_jets import shuffle,trace,remove
from ramsey_four_stay_face_modes import modes
from ramsey_three_stay_dual_seed import det

@lru_cache(None)
def cap():return [(l,e,tuple(q.items())) for (l,e),q in modes(None).items()]

def nested(d,n):
    q=Counter()
    for l,e,co in cap():
        if any(a<b or (not k and a!=b) for k,a,b in zip(l,n,e)):continue
        w=(-1)**sum(e)*prod(comb(a,b) for a,b in zip(n,e));k=[sum(a-b for a,b,h in zip(n,e,l) if h==s) for s in range(1,5)]
        for j,v in co:
            i=tuple(a+b-1 for a,b in zip(k,j));
            if min(i)>=0:q[i]+=v*w
    return {i:v for i,v in q.items() if v}

SEED=tuple((k,pos,tuple(map(int,s))) for k,pos,codes in (
    (2,0,'011 012 013 021 022 030 031 040 111 112 120 121 130 211 220'),(2,1,'111 112 120 121 130 220'),
    (1,0,'011 012 013 021 031 101 102'),(1,1,'113'),(0,0,'003 004 012 013 021'),(0,2,'004')) for s in codes.split())

def input_at(d,kind,pos,xyz):
    i=list(xyz);i.insert(pos,d-sum(xyz));a,b,c,e=i
    if not kind:return nested(d,i)
    return shuffle({(a,b):1},{(c,e):1}) if kind==2 else shuffle({(a,b,c):1},{(e,):1})

def offsets(pos,xyz,kind):
    # Each raw shuffle monomial has exactly one exponent d minus a small offset.
    # Variable denominators in w(a,b,c)/w(m,0,0) divide (a+b+2)(b+c+2)m².
    keys=set()
    for a,b,c,e in input_at(100,kind,pos,xyz):
        for v in (a+b+2,b+c+2,a+b+c):
            if v>50:keys.add(v-100)
    return sorted(keys)

def cols(d):
    Z={(1,d),(2,d),(3,2),(4,2)};T={(s,i) for s in range(5) for i in range((2,3,1,2,2)[s],d+1-int(s==4)) if i<=4 or i>=d-4}
    return sorted(T-Z),T

def trim(q):
    while q and not q[-1]:q.pop()
    return q

def interpolate(v):
    """Power polynomial in h=d-32 from consecutive exact values."""
    g=[F(1)];q=[F(0)]*len(v);i=0
    while v:
        for j,b in enumerate(g):q[j]+=v[0]*b
        v=[b-a for a,b in zip(v,v[1:])];g=[((g[j-1] if j else 0)-i*(g[j] if j<len(g) else 0))/F(i+1) for j in range(len(g)+1)];i+=1
    return trim(q)

def evalp(q,x):
    z=0
    for v in reversed(q):z=z*x+v
    return z

def divide(q,x):
    # quotient by h-x for a known common root
    if not q:return []
    t=[0]*len(q);b=0
    for j in reversed(range(1,len(q))):b=q[j]+x*b;t[j-1]=b
    assert q[0]+x*b==0;return trim(t)

def polyrow(kind,pos,xyz):
    ofs=offsets(pos,xyz,kind) if kind else [];D=lambda d:prod((d+k)**4 for k in ofs)*(d+3)*(d*d-d-4) if kind else 1
    # All other factors are constant. For the closing correction the m+2
    # denominator in J_d(B_m) cancels the m+2 in 1/w(m,0,0).
    deg=4*len(ofs)+16 if kind else 4
    vs=[]
    for d in range(32,32+deg+1):
        K=input_at(d,kind,pos,xyz);r=trace(remove(K,d) if kind else K);c,T=cols(d);assert not r.keys()-T
        vs.append([F(r.get(k,0))*D(d) for k in c])
    row=[interpolate(list(v)) for v in zip(*vs)];scale=lcm(*(z.denominator for q in row for z in q));row=[[int(z*scale) for z in q] for q in row]
    # Remove only factors that cannot vanish for h>=0.
    for root in range(-40,0):
        while all(evalp(q,root)==0 for q in row):row=[divide(q,root) for q in row]
    g=gcd(*(z for q in row for z in q));assert g;return [[z//g for z in q] for q in row]

def main():
    for d in range(16,32):
        M0=[];c,T=cols(d)
        for kind,pos,xyz in SEED:
            K=input_at(d,kind,pos,xyz);r=trace(remove(K,d) if kind else K);assert not r.keys()-T
            scale=lcm(*(v.denominator for v in r.values()));M0.append([int(scale*r.get(i,0)) for i in c])
        assert det(M0)
    M=[polyrow(*s) for s in SEED];deg=sum(max(map(len,r))-1 for r in M)
    seq=[det([[evalp(q,h) for q in r] for r in M]) for h in range(deg+1)];sgn=1 if seq[0]>0 else -1;assert seq[0];nn=0
    while seq:
        assert sgn*seq[0]>=0;nn+=bool(seq[0]);seq=[b-a for a,b in zip(seq,seq[1:])]
    print('35-column endpoint seed; degree bound',deg,'; nonzero Newton coefficients',nn,'all one sign')

if __name__=='__main__':main()
