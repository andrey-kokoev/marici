"""Dyadic cover of both rational hinge charts. Outward binary64 intervals.
Only a strictly excluded equation or strictly negative radicand prunes a box.
Unknown divisions widen; singular reflection/pole equations are cleared.
"""
import numpy as np
from itertools import product
from check_35_pole_selection import frame


def down(x):return np.nextafter(x,-np.inf)
def up(x):return np.nextafter(x,np.inf)
class I:
    __array_priority__=100
    def __init__(self,l,h=None):self.l=np.asarray(l,dtype=float);self.h=self.l if h is None else h
    def __add__(a,b):
        b=cast(b);return I(down(a.l+b.l),up(a.h+b.h))
    __radd__=__add__
    def __neg__(a):return I(-a.h,-a.l)
    def __sub__(a,b):return a+-cast(b)
    def __rsub__(a,b):return cast(b)+-a
    def __mul__(a,b):
        b=cast(b);v=np.broadcast_arrays(a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h);return I(down(np.minimum.reduce(v)),up(np.maximum.reduce(v)))
    __rmul__=__mul__
    def __truediv__(a,b):
        b=cast(b);bad=(b.l<=0)&(b.h>=0);return a*I(np.where(bad,-np.inf,down(1/b.h)),np.where(bad,np.inf,up(1/b.l)))
    def __rtruediv__(a,b):return cast(b)/a
    def excludes(a):return (a.l>0)|(a.h<0)
def cast(x):return x if isinstance(x,I) else I(x)
def add(x,y):return tuple(i+j for i,j in zip(x,y))
def sub(x,y):return tuple(i-j for i,j in zip(x,y))
def scale(x,s):return tuple(i*s for i in x)
def dot(x,y):return sum(i*j for i,j in zip(x,y))
def cross(x,y):return tuple(x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3] for i in range(3))


def possible(t,chart,p,mask,rows):
    bad=np.zeros_like(t.l,dtype=bool)
    def root(x):
        x=cast(x);bad[:]|=x.h<0
        return I(down(np.sqrt(np.maximum(0,x.l))),up(np.sqrt(np.maximum(0,x.h))))
    h=root(5);r=root((5+h)/10);X=r*(h-1)/4;Y=(1+h)/4;B=-r*(1+h)/4
    a=(r,0,0);b=(B,-.5,0);w=(X,-Y,0);head=(X,Y,0);n=(B,.5,0);mid=scale(add(a,b),.5);v=sub(w,mid)
    c=chart*(1-t*t)/(1+t*t);s=2*t/(1+t*t)
    x=add(mid,add(scale(v,c),(0,0,root(dot(v,v))*s)));y=sub(w,(0,0,1));axis=sub(b,a);d=sub(x,y)
    pole=add(scale(add(x,y),.5),scale(axis,p*root((1-dot(d,d)/4)/dot(axis,axis))))
    P=[a,head,n,b,w,pole,x,y];A=[]
    for j,row in enumerate(rows):
        i,k,l=[P[q] for q in row];u=sub(k,i);v=sub(l,i);N=cross(u,v);D=dot(N,N)
        off=scale(add(scale(cross(v,N),dot(u,u)),scale(cross(N,u),dot(v,v))),1/(2*D))
        A.append(add(add(i,off),scale(N,(1 if mask>>j&1 else -1)*root((1-dot(off,off))/D))))
    u,v,w1=[sub(q,A[0]) for q in A[1:]];M=cross(v,w1),cross(w1,u),cross(u,v);D=dot(u,M[0]);z=tuple(sum(dot(k,k)*m[j] for k,m in zip((u,v,w1),M)) for j in range(3))
    bad|=(dot(z,z)-4*D*D).excludes()
    def reflected(i,j,k,old):
        N=cross(sub(j,i),sub(k,i));D=dot(N,N);return sub(scale(old,D),scale(N,2*dot(sub(old,i),N))),D
    q,e=reflected(a,n,A[0],head);v,f=reflected(x,y,A[1],pole);z=sub(scale(q,f),scale(v,e));bad|=(dot(z,z)-(e*f)*(e*f)).excludes()
    # Deflate the collapsed plane (x,y,A[1]) without dividing by A[1]-x.
    # x_xy=k*v_xy: mid and v are both on the perpendicular bisector of
    # (a,b), through the pentagon origin. x-a is unit, so the squared
    # distance errors at head,w are 2*k*v.(a-head), 2*k*v.(a-w).
    # k=0 gives a forbidden old contact x--head. For k!=0 write
    # A[1]-x=k*(F+lambda*N), with F the tangential solution below.
    V=sub(w,mid);k=c+dot(mid,V)/dot(V,V);u=sub(head,pole);v=sub(w,pole);N=cross(u,v);D=dot(N,N)
    F=scale(add(scale(cross(v,N),dot(V,sub(a,head))),scale(cross(N,u),dot(V,sub(a,w)))),1/D)
    xp=sub(x,pole);B0=dot(xp,N);E=k*dot(F,F)+2*dot(xp,F)
    # Distance to pole fixes lambda. Use the arm's signed normal side.
    den=B0+(1 if mask&2 else -1)*root(B0*B0-D*k*E)
    direction=add(F,scale(N,-E/den));normal=cross(sub(y,x),direction);f=dot(normal,normal)
    v=sub(scale(pole,f),scale(normal,2*dot(sub(pole,x),normal)))
    z=sub(scale(q,f),scale(v,e));bad|=den.excludes() & (dot(z,z)-(e*f)*(e*f)).excludes()
    return ~bad


def audit(depth=24):
    rows=frame()[-1];survivors=[]
    for chart,p,mask in product((1,-1),(1,-1),range(16)):
        ids=np.arange(-256,256);k=8
        while len(ids):
            ok=possible(I(ids/2**k,(ids+1)/2**k),chart,p,mask,rows);ids=ids[ok]
            if k==depth:break
            ids=np.concatenate((2*ids,2*ids+1));k+=1
        if len(ids):survivors.append((chart,p,mask,len(ids),min(ids)/2**k,(max(ids)+1)/2**k))
    print('surviving branch covers:',survivors,flush=True)
    return survivors
if __name__=='__main__':
    import sys
    with np.errstate(all='ignore'):
        remaining=audit(int(sys.argv[1]) if len(sys.argv)>1 else 22)
    if remaining:raise SystemExit('unresolved intervals (not witnesses)')
