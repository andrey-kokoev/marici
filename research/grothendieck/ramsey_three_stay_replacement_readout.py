"""Matrix-free replacement coordinate and symbolic proof on every cap-expansion cell.
Uses ordinary sparse polynomial arithmetic over Q. Nothing is interpolated in
the proof. Three variables stand for the unbounded input multiplicities.
"""
from fractions import Fraction as F
from itertools import product
from math import factorial
from ramsey_three_stay_joint_corner import ops
from ramsey_three_stay_zero_face import mul


def weight(a,b,c):
    d=a+b+c;p=a+b+2;q=b+c+2
    return (27-3*d*d+(d-6)*q+(2*d-3)*p
            -F(4*(d+3)*(a+1),p)+F(2*(d+3)*(d-1)*(c+1),q))


def replacement_coordinate(d,K):
    if d<5 or any(sum(k)!=d for k in K):raise ValueError('expected a homogeneous response at d>=5')
    return sum((v*weight(*k) for k,v in K.items()),F(0))/(d*d-9)


Z=(0,0,0);unit=tuple(tuple(int(i==j) for j in range(3)) for i in range(3))
def sc(p,k):return {e:k*v for e,v in p.items() if k*v}
def const(k):return sc({Z:1},k)
def add(*ps):
    q={}
    for p in ps:
        for e,v in p.items():q[e]=q.get(e,0)+v
    return {e:v for e,v in q.items() if v}

def shift(p,c):return add(p,const(c))
def sub(p,q):return add(p,sc(q,-1))
def polprod(*ps):
    w=const(1)
    for p in ps:w=mul(w,p)
    return w

def falling(p,e):return sc(polprod(*(shift(p,-j) for j in range(e))),F(1,factorial(e)))

def divide(n,den):
    # Long division in one variable; leading coefficient of affine den is scalar.
    var=next(i for i,u in enumerate(unit) if den.get(u));q={};r=n
    while r:
        key=max(r,key=lambda e:(e[var],e));
        if key[var]==0:break
        e=list(key);e[var]-=1;t={tuple(e):F(r[key],den[unit[var]])};q=add(q,t);r=sub(r,mul(t,den))
    assert not r,(n,den,r)
    return q


def prove_sum(terms,d,expected):
    # Terms are (output exponent polynomials, coefficient polynomial). Group
    # reciprocal terms with the same normalized affine denominator before dividing.
    poly=sc(expected,-1);groups={}
    def fraction(n,den):
        nonlocal poly
        if not n:return
        k=next((den[e] for e in unit if e in den),0)
        if not k:poly=add(poly,sc(n,F(1,den[Z])));return
        key=tuple(sorted(sc(den,F(1,k)).items()));groups[key]=add(groups.get(key,{}),sc(n,F(1,k)))
    base=shift(sc(mul(d,d),-3),27);g1=sc(shift(d,3),-4);g2=sc(mul(shift(d,3),shift(d,-1)),2)
    for (a,b,c),w in terms:
        p=shift(add(a,b),2);q=shift(add(b,c),2)
        poly=add(poly,mul(w,add(base,mul(shift(d,-6),q),mul(shift(sc(d,2),-3),p))))
        fraction(polprod(w,g1,shift(a,1)),p);fraction(polprod(w,g2,shift(c,1)),q)
    for key,n in groups.items():poly=add(poly,divide(n,dict(key)))
    assert not poly,poly


def cell(idx,expansion=ops):
    # 5 denotes 5+an independent indeterminate. Every support decision below
    # is constant on this cell (derivative orders <=2; final shift >=-1).
    x=[add(const(a),{u:1} if a==5 else {}) for a,u in zip(idx,unit)];terms={}
    for (l,*es),coeffs in expansion().items():
        if any(a<e or (not u and a!=e) for a,e,u in zip(idx,es,l)):continue
        g=sc(polprod(*(falling(a,e) for a,e in zip(x,es))),(-1)**sum(es));ys=[add(*(shift(a,-e) for a,e,u in zip(x,es,l) if u==s)) for s in (1,2,3)]
        for j,v in coeffs.items():
            y=[shift(a,i-1) for a,i in zip(ys,j)]
            if any(a.get(Z,0)<0 for a in y):continue
            k=tuple(tuple(sorted(p.items())) for p in y);terms[k]=add(terms.get(k,{}),sc(g,v))
    prove_sum([(tuple(map(dict,k)),v) for k,v in terms.items() if v],add(*x),{})


def main():
    d={unit[0]:1};terms=[]
    for j in range(3):
        u,v=[i for i in range(3) if i!=j];k=[{}, {}, {}];k[j]=shift(d,-2);k[u]=k[v]=const(1);terms.append((k.copy(),const(3)));k[u]=const(2);k[v]={};terms.append((k,const(-2)))
    prove_sum(terms,d,shift(mul(d,d),-9))
    count=0
    for idx in product(range(6),repeat=3):
        if idx[2] and idx[1]+idx[2]>=2 and sum(idx)>=5:cell(idx);count+=1
    print('symbolic nested cells with zero response:',count,'; replacement response: d^2-9')

if __name__=='__main__':main()
