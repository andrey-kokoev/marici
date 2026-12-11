"""Exact three-line projection of four-stay tests after removal of the J-m pivots.
Coordinates 0,1,2 are the 22,31,13 cut splits. See the proof for the recurrence.
"""
from collections import Counter
from fractions import Fraction as F
from ramsey_four_stay_critical import shuffle,pivot,p,compositions,order_counter,critical
from ramsey_three_stay_replacement_readout import weight


def alpha(a,b,c):
    m=a+b+c;return F((c-1)*(b-a)*(m+3)*(m+2),m*m*(a+b+2))


def line(d,a,b,c,e):
    assert a+b+c+e==d
    z=Counter();z[a+b]+=1;z[c+e]+=1;z[a+c]+=4
    y=Counter();y[d-b]+=3;y[d-e]+=3
    x=Counter();x[a]+=3;x[c]+=3
    L=F(0)
    for i,j,k,h in ((a,b,c,e),(c,e,a,b)):
        m=i+j+k
        if not h:
            L+=alpha(i,j,k)*weight(m,0,0);continue
        if m<4:continue
        f=alpha(i,j,k);z[d]-=2*f;z[m]-=2*f;y[d]-=3*f;y[m]-=f;x[h]-=f;x[m]-=3*f
        L-=f*alpha(m,0,h)*weight(d,0,0)
    l=L/(-F((d+3)*(d*d-d-4),2*d));z[2]-=l;z[d-2]-=l;z[d]-=4*l
    y[d]-=6*l;x[2]-=3*l;x[d-2]-=3*l
    return {(s,i):v for s,row in enumerate((z,y,x)) for i,v in row.items() if v}


def trace(K):
    t=Counter()
    for (a,b,c,e),v in K.items():t[0,a+b]+=v;t[1,a+b+c]+=v;t[2,a]+=v
    return {k:v for k,v in t.items() if v}


def direct_check():
    from ramsey_three_stay_replacement_readout import unit,add,shift,sub,mul,prove_sum
    a,b,c=[{u:1} for u in unit];m=add(a,b,c);w=shift(add(a,b),2)
    prove_sum([((a,b,c),w),((a,c,b),w),((c,a,b),w)],m,mul(mul(shift(c,-1),sub(b,a)),shift(m,3)))
    for a,b,c,e in ((1,2,2,0),(1,3,2,4),(5,0,2,1),(4,2,5,2),(1,1,1,5)):
        d=a+b+c+e;K=shuffle({(a,b):1},{(c,e):1});C=shuffle({(2,0):1},{(d-2,0):1})
        def J(K,m):return sum(weight(*i[:3])*v for i,v in K.items() if i[3]==d-m)
        for m in range(4,d):
            v=J(K,m)/weight(m,0,0);B=shuffle({(d-m,):1},{(m,0,0):1});K.subtract({i:v*x for i,x in B.items()})
        v=J(K,d)/J(C,d);K.subtract({i:v*x for i,x in C.items()});assert trace(K)==line(d,a,b,c,e)


SEED=((0,(0,1,1)),(0,(0,1,2)),(0,(0,1,3)),(0,(0,2,1)),(0,(0,2,2)),(0,(0,3,0)),(0,(0,3,1)),(0,(0,4,0)),(0,(1,1,1)),(0,(1,1,2)),(0,(1,2,0)),(0,(1,2,1)),(0,(1,3,0)),(0,(2,1,1)),(1,(1,1,1)),(1,(1,1,2)),(1,(1,3,0)),(1,(2,2,0)))

def seed_det(d):
    from ramsey_three_stay_dual_seed import det
    T={(s,i) for s in (0,1,2) for i in list(range((2,3,1)[s],5))+list(range(d-4,d+1))};cols=sorted(T-{(1,d),(2,d),(2,d-1),(2,d-2),(2,4),(1,d-4)});H=[]
    for pos,xyz in SEED:
        v=list(xyz);v.insert(pos,d-sum(xyz));a,b,c,e=v;row=line(d,*v);assert row.keys()<=T and (1,d-4) not in row
        D=(d*d-d-4)*(a+b+c)**2*(a+b+2)*(a+c+e)**2*(c+e+2)
        t=[F(row.get(i,0)*D) for i in cols];assert all(z.denominator==1 for z in t);H.append([int(z) for z in t])
    return det(H)


def seed_proof():
    # Cleared entries have degree <=16. Fixed and moving column indices
    # remain distinct for d>=16. Exact Newton coefficients certify the sign.
    vals=[seed_det(d) for d in range(16,16+18*16+1)];assert vals[0];s=1 if vals[0]>0 else -1;nn=0
    while vals:
        assert s*vals[0]>=0;nn+=bool(vals[0]);vals=[b-a for a,b in zip(vals,vals[1:])]
    print('endpoint seed certified; nonzero Newton coefficients',nn)


def small():
    for d in range(5,16):
        P={}
        for a,b,c,e in compositions(d,4):
            if min(a,c)<1 or min(a+b,c+e)<2:continue
            pivot({i:w.numerator*pow(w.denominator,-1,p)%p for i,w in line(d,a,b,c,e).items()},P)
        assert len(P)==(5 if d==5 else 3*d-7)
        if d==5:
            rec=order_counter((1,3,7,15))
            for i in compositions(d,4):
                if i[3] and sum(i[2:])>=2 and sum(i[1:])>=3:pivot(trace(critical(rec(15,i)[1])),P)
            assert len(P)==3*d-5;rec.cache_clear()


def closing():
    ds=[]
    for d in range(6,12):
        z=[]
        for j in (0,1):
            rec=order_counter((7,15));K=critical(rec(15,(j,d-j))[1],True);rec.cache_clear()
            z.append(((-1)**d*K.get((d,0,0,0),0),(-1)**d*sum(v*(6*(a+b)+d-4*(a+b+c)-4*a) for (a,b,c,e),v in K.items())))
        assert [v[0] for v in z]==[-24,-18];det=z[0][0]*z[1][1]-z[1][0]*z[0][1];assert det>0
        if d>=7:ds.append(det)
    # The first column is constant (degree bound three), the moment has degree
    # <=4 once d>=7 by the four-cut expansion. Five exact samples now suffice.
    nums=[]
    while ds:nums.append(ds[0]);ds=[y-x for x,y in zip(ds,ds[1:])]
    assert nums==[39384,32040,14400,3312,288];print('closing determinant Newton coefficients:',nums)

if __name__=='__main__':direct_check();seed_proof();small();closing()
