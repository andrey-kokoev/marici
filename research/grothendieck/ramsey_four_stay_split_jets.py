"""Two first normal derivatives on the paired line with all value traces fixed."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from ramsey_four_stay_critical import shuffle,pivot,p,compositions,order_counter,critical
from ramsey_four_stay_paired_line import weight

@lru_cache(None)
def star(d,m):return shuffle({(m,0,0):1},{(d-m,):1})
@lru_cache(None)
def close(d):return shuffle({(2,0):1},{(d-2,0):1})
def J(K,m,d):return sum(weight(*i[:3])*v for i,v in K.items() if d-i[3]==m)
def remove(K,d):
    K=Counter(K)
    for m in sorted({d-i[3] for i in K if 4<=d-i[3]<d}):
        v=J(K,m,d)/weight(m,0,0);K.subtract({i:v*w for i,w in star(d,m).items()})
    v=J(K,d,d)/J(close(d),d,d);K.subtract({i:v*w for i,w in close(d).items()});return {i:w for i,w in K.items() if w}
def trace(K):
    out=Counter()
    for (a,b,c,e),v in K.items():
        j=a+b;out[0,j]+=v;out[1,j+c]+=v;out[2,a]+=v;out[3,j]+=(b-a)*v;out[4,j]+=(e-c)*v
    return {k:v for k,v in out.items() if v}
def mod(v):return {k:x.numerator*pow(x.denominator,-1,p)%p for k,x in v.items()}
def rows(d,kind):
    for a,b,c,e in compositions(d,4):
        if kind==2 and min(a,c)>=1 and min(a+b,c+e)>=2:yield shuffle({(a,b):1},{(c,e):1})
        if kind==1 and min(a,e)>=1 and a+b>=2 and a+b+c>=4:yield shuffle({(a,b,c):1},{(e,):1})
def check(d):
    P={};r=[]
    for kind in (2,1):
        for K in rows(d,kind):pivot(mod(trace(remove(K,d))),P)
        r.append(len(P))
    rec=order_counter((1,3,7,15));new=[]
    for i in compositions(d,4):
        if i[3] and sum(i[2:])>=2 and sum(i[1:])>=3 and pivot(trace(critical(rec(15,i)[1])),P):new.append(i)
    rec.cache_clear();return r,len(P),new

def recurrence_check(j,h):
    # The proof uses the displayed coefficients algebraically. This is a
    # separate check from the definition by interleaving words.
    from ramsey_four_stay_paired_line import alpha
    d=j+h;C=[(0,j),(0,h),(1,j),(2,j),(2,h),(3,j),(3,h),(4,j),(4,h),(1,h+1)]
    T={(s,i) for s in range(5) for i in range((2,3,1,2,2)[s],d+1-int(s==4)) if i<=j or i>=h}
    f=alpha(2,0,j-2)
    data=[((j,0,h,0),[1,1,0,3,3,-j,-h,-h,-j,0]),((1,j-1,h,0),[1,1,0,0,3,j-2,-h,-h,j-2,3]),((1,h,j-1,0),[4,0,3,0,0,0,0,0,0,0]),((j-1,0,h,1),[0,0,0,0,3,0,0,0,0,0]),((j-1,1,h,0),[1,1,0,0,3,2-j,-h,-h,2-j,0]),((2,0,j-2,h),[4-2*f,0,3-f,-3*f,-f,2*j*f,0,0,0,0]),((2,j-2,h,0),[1,1,0,0,3,j-4,-h,-h,j-4,0]),((1,1,j-2,h),[0,0,3,0,0,0,0,0,0,0]),((1,h,0,j-1),[2,0,0,0,0,0,0,-2*h,0]),((1,h-1,1,j-1),[2,2,0,0,0,0,2*(h-2),-2*(h-2),0])]
    for r,((a,b,c,e),v) in enumerate(data):
        K=shuffle({(a,b):1},{(c,e):1}) if r<8 else shuffle({(a,b,c):1},{(e,):1});z=trace(remove(K,d));assert z.keys()<=T and (1,h) not in z
        assert [z.get(k,0) for k in C[:len(v)]]==v

def main():
    for j,h in ((5,11),(9,13),(17,65)):recurrence_check(j,h)
    for d in range(5,16):
        rr,r,gs=check(d);assert r==5*d-10;print(d,rr,r,'trace-zero derivative rank',r-(3*d-5))

if __name__=='__main__':main()
