"""Exact pin-padding balance tests. See ramsey_pin_balance_test.md.

Derive the binomial weights from binary splits and pin-hit incidences.
Use exact polynomial division to separate finite integer hits from the tail.
"""
from collections import Counter
from fractions import Fraction
from math import comb,factorial,gcd,lcm,prod
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse,os,subprocess
from ramsey_two_carry_witness import splits

X=(2,1,24,4,4)
Y=(56,56,56,7,7,7)


def cores(exe,graph,signatures):
    """Return all nonempty pin multiplicity partitions and their frequencies."""
    data=''.join(' '.join(map(str,graph))+';'+' '.join(map(str,h))+'\n' for h in signatures)
    out=subprocess.check_output([exe],input=data,text=True).splitlines()
    assert len(out)==len(signatures)
    result=Counter()
    for line in out:
        for row in line.split():
            n,vs=row.split(':');v=tuple(int(x) for x in vs.split(',') if x)
            result[v]+=int(n)
    return result


def weights(cores):
    ans=Counter()
    for parts,n in cores.items():
        j=sum(parts);ans[j]+=n*(factorial(j)//prod(factorial(v) for v in parts))
    return ans


def signatures(hits,start):
    a=sum(1<<(start-v) for v in hits);assert len(hits)-a.bit_count()==2
    # Both binary splits already fit at the start. Translation therefore
    # preserves the full split lists, not just the exhibited lower profile.
    assert start-max(hits)>=2
    spec=[[],[]]
    for ex in splits(a,2):
        p=max(ex);assert p-start in (0,1)
        spec[p-start].append(tuple(sorted(p-e for e in ex)))
    return a,spec


# Polynomials in ascending powers. Integer coefficients unless otherwise noted.
def trim(v):
    v=list(v)
    while v and not v[-1]:v.pop()
    return v


def add(v,w):
    return trim([(v[i] if i<len(v) else 0)+(w[i] if i<len(w) else 0)
                 for i in range(max(len(v),len(w)))])


def scale(v,c):return trim([c*a for a in v])


def times(v,w):
    out=[0]*(len(v)+len(w))
    for i,a in enumerate(v):
        for j,b in enumerate(w):out[i+j]+=a*b
    return trim(out)


def divrem(v,w):
    if not w:raise ZeroDivisionError()
    rem=list(v);q=[0]*max(0,len(v)-len(w)+1)
    while len(rem)>=len(w):
        i=len(rem)-len(w);c=Fraction(rem[-1],w[-1]);q[i]=c
        for j,b in enumerate(w):rem[i+j]-=b*c
        rem=trim(rem)
    return trim(q),rem


def primitive(v):
    if not v:return []
    v=scale(v,lcm(*(Fraction(x).denominator for x in v)))
    v=list(map(int,v));g=gcd(*v);return [x//g for x in v]


def reduce_ratio(n,d):
    if not d:raise ValueError('upper pin class is absent')
    a,b=n,d
    while b:a,b=b,primitive(divrem(a,b)[1])
    n,r=divrem(n,a);assert not r
    d,r=divrem(d,a);assert not r
    joined=primitive(n+[0]+d);cut=len(n)+1
    if joined[-1]<0:joined=scale(joined,-1)
    return joined[:len(n)],joined[cut:]


def at(v,x):
    y=0
    for a in reversed(v):y=y*x+a
    return y


def binomial_poly(w,shift):
    ans=[];fall=[1]
    for j in range(max(w,default=0)+1):
        if j in w:ans=add(ans,scale(fall,Fraction(w[j],factorial(j))))
        fall=times(fall,[shift-j,1])
    return ans


def forever_positive(v,p):
    # All forward differences nonnegative at p, strictly positive value.
    values=[at(v,p+i) for i in range(len(v))]
    if not values or values[0]<=0:return False
    while values:
        if values[0]<0:return False
        values=[b-a for a,b in zip(values,values[1:])]
    return True


def bezout_constant(P,Q):
    # Verify the integer-polynomial identity AP+BQ=D.
    a,b=P,Q;s,t=[1],[];u,v=[],[1]
    while b:
        q,r=divrem(a,b);a,b=b,r
        s,t=t,add(s,scale(times(q,t),-1));u,v=v,add(u,scale(times(q,v),-1))
    assert len(a)==1
    s=scale(s,1/Fraction(a[0]));u=scale(u,1/Fraction(a[0]))
    D=lcm(*(Fraction(x).denominator for x in s+u))
    assert add(times(scale(s,D),P),times(scale(u,D),Q))==[D]
    return D


def integer_test(wl,wu,b,start):
    # Domain here begins where both binomial weights are positive. These
    # nonnegative weights then stay positive, so cancellation of a common
    # polynomial factor cannot introduce a spurious integer hit.
    assert wl and wu and min(wl)<=start and min(wu)<=start+1
    P,Q=reduce_ratio(times([b,b],binomial_poly(wl,0)),binomial_poly(wu,1))
    if len(Q)==1:
        # A positive rational polynomial on this domain: integer iff its
        # integer numerator vanishes modulo its constant denominator.
        return P,Q,('congruence',Q[0])
    D=bezout_constant(P,Q)
    S,R=divrem(P,Q);assert R
    L=lcm(*(Fraction(x).denominator for x in S)) if S else 1
    # S(p) lies on the 1/L lattice. Prove 0 < |R/Q| < 1/L on the tail;
    # this excludes integer hits there and avoids factoring a
    # potentially huge Bezout constant. Each polynomial has positive lead.
    guards=[scale(R,1 if R[-1]>0 else -1),add(Q,scale(R,L)),add(Q,scale(R,-L))]
    end=start
    while not all(forever_positive(v,end) for v in guards):end=start+2*(end-start)+1
    hits=[]
    for p in range(start,end):
        ratio=Fraction(at(P,p),at(Q,p))
        if ratio.denominator==1 and ratio>0:
            assert D%at(Q,p)==0
            hits.append((p,int(ratio)))
    return P,Q,('tail',end,hits)


def verify(exe,label,b,hits,start,graphs):
    a,ss=signatures(hits,start);cp=[Counter(),Counter()]
    for graph in graphs:
        from ramsey_native_finish import orbit_size
        for v,hs in zip(cp,ss):
            for j,n in weights(cores(exe,graph,hs)).items():v[j]+=orbit_size(graph)*n
    wl,wu=cp
    if not wu:
        print(label,'has no upper profiles');return [],[],('absent',)
    first=max(start,min(wl),min(wu)-1)
    P,Q,certificate=integer_test(wl,wu,b,first)
    value=lambda w,p:sum(n*comb(p,j) for j,n in w.items())
    for p in range(first,first+5):
        assert Fraction(at(P,p),at(Q,p))==Fraction(b*(p+1)*value(wl,p),value(wu,p+1))
    print(label, 'starting a =',a,'p =',start,'first two-class ratio at',first,'=',Fraction(at(P,first),at(Q,first)),
          'reduced degrees =',(len(P)-1,len(Q)-1),'certificate =',certificate)
    return P,Q,certificate


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.parse_args()
    assert integer_test({0:1},{0:2},1,0)==([1,1],[2],('congruence',2))
    # Nonzero polynomial part: (4p+16)/(p+2)=4+8/(p+2).
    assert integer_test({0:4,1:1},{1:1,2:1},2,0)[2][2]==[(0,8),(2,6),(6,5)]
    with TemporaryDirectory() as tmp:
        exe=Path(tmp)/('cores.exe' if os.name=='nt' else 'cores')
        subprocess.run(['rustc','-O','-C','overflow-checks=yes',Path(__file__).with_name('ramsey_pin_signature_cores.rs'),'-o',exe],check=True)
        for hits,start in [([0,1,1,*range(2,14)],20),([0,1,1,*range(2,10),11,12,13,14],21)]:
            assert any(sum(v)<=start for v in cores(exe,Y,[hits]))
            assert any(sum(v)<=start for v in cores(exe,X,[hits]))
            P,Q,c=verify(exe,'shared b=15',15,hits,start,[X]);assert c[0]=='tail' and not c[2]
        # Both four-vertex shapes realize these hits. At p=10 even the
        # whole upper class cannot dominate the scaled lower weight.
        hs=[0,1,1,*range(2,8)];gs=[(2,1,8,4),(8,8,8,7)]
        assert all(any(sum(v)<=9 for v in cores(exe,g,[hs])) for g in gs)
        P,Q,c=verify(exe,'shared b=9',9,hs,9,gs)
        assert Fraction(at(P,10),at(Q,10))==Fraction(1296,443) and c==('tail',11,[])
        # Positive control: a=20*2^(p-3), b=4. At p=3 the two pin classes
        # cancel at top degree 3+18. Test the entire padding family.
        P,Q,c=verify(exe,'b=4 control',4,[0,1,1,1],3,[(0,0)])
        assert c[0]=='tail' and c[2]==[(3,18),(4,8),(5,5)]


if __name__=='__main__':main()
