"""Explicit reflection-orbit mask polynomial: same update at every depth on P8.
Coefficient is orbit SUM. Product of a test orbit is invariant before multiplying.
"""
from collections import Counter
from functools import lru_cache
from itertools import product
import argparse

N=8;R=[int(f'{i:08b}'[::-1],2) for i in range(256)];I=[x for x in range(256) if not x&(x<<1)]

def extend(poly,Q,g,path,stats):
    d=len(path);v=len(Q)-1;D=d+1;new=1<<d
    assert v==d
    if any(Q[d]>>i&1 and Q[d]&Q[i] for i in range(d)):return {},{}
    # Pack each representative and its reflection in the key; union is componentwise OR.
    tests=set()
    for J in range(new,2*new):
        if any(Q[i]&J for i in range(D) if J>>i&1):continue
        for x in I:
            if x.bit_count()!=g+1-J.bit_count():continue
            h=sum(x<<(8*i) for i in range(D) if J>>i&1);r=sum(R[x]<<(8*i) for i in range(D) if J>>i&1);tests.add((min(h,r),max(h,r)))
    st=poly
    for h,r in sorted(tests,key=lambda z:(z[0].bit_count(),z)):
        if not h:st={};break
        nxt=st.copy();f=[(h,r,-1)] if h==r else [(h,r,-1),(r,h,-1),(h|r,h|r,1)]
        for (u,w),k in st.items():
            for a,b,sign in f:
                x=u|a;y=w|b;key=(x,y) if x<=y else (y,x);nxt[key]=nxt.get(key,0)+sign*k
        stats[1]+=len(f)*len(st);st={k:v for k,v in nxt.items() if v};stats[0]=max(stats[0],len(st))
    inc=poly.copy()
    for k,v in st.items():inc[k]=inc.get(k,0)-v
    return st,{k:v for k,v in inc.items() if v}

@lru_cache(maxsize=500000)
def free(Q,m):
    # Vertex-by-vertex count of admissible contacts on a path. One mask byte per slot.
    if not m:return 1
    b=m&-m;i=(b.bit_length()-1)//8;v=b>>(8*i);ban=b|(((v<<1|v>>1)&255)<<(8*i))
    ban|=sum(v<<(8*j) for j in range(len(Q)) if Q[i]>>j&1)
    return free(Q,m^b)+free(Q,m&~ban)

def audit(depth,select=None):
    from ramsey_graded_twin_kernel import direct
    G=tuple(sum(1<<j for j in range(N) if abs(i-j)==1) for i in range(N));ref=direct(G);stats=[0,0];counts={}
    def visit(Q,path,poly,mask):
        d=len(path)
        if d:
            value=sum(v*free(Q,((1<<(8*d))-1)^u) for (u,_),v in poly.items());counts[d,mask,path]=value
            if d<=3:assert value==ref[d,mask,path],(d,mask,path,value)
        if d==depth:return
        for nb in range(1<<d):
            mm=mask|(nb<<(d*(d-1)//2))
            if select and d>=3 and ((mask,path)!=select[:2] or select[2] not in (-1,nb)):continue
            qq=tuple(x|((nb>>j&1)<<d) for j,x in enumerate(Q))+(nb,);out=extend(poly,qq,4+path.count('1'),path,stats)
            for delta,state in enumerate(out):visit(qq,path+str(delta),state,mm)
    visit((),'',{(0,0):1},0);return counts,stats

def check_fourth(mask,path):
    # Independently grow the specified three-step prefix, keeping its full list
    # of independent sets. At each leaf test all named fourth rows directly.
    out=Counter();n=N
    def visit(d,sets):
        a=max(x.bit_count() for x in sets);M=[x for x in sets if x.bit_count()==a]
        for s in sets:
            gain=int(any(not x&s for x in M));nb=s>>n
            if d==3:out[4,mask|(nb<<3),path+str(gain)]+=1
            elif nb==(mask>>(d*(d-1)//2))&((1<<d)-1) and gain==int(path[d]):visit(d+1,sets+[x|(1<<(n+d)) for x in sets if not x&s])
    visit(0,I);return out

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--fourth',nargs=3,metavar=('MASK','PATH','NEIGHBORS'));args=p.parse_args();s=(int(args.fourth[0]),args.fourth[1],int(args.fourth[2])) if args.fourth else None
    c,st=audit(4 if s else 3,s)
    if s:
        ref=check_fourth(*s[:2]);assert all(v==ref[k] for k,v in c.items() if k[0]==4)
    print('third',sum(v for (d,m,p),v in c.items() if d==3),'largest live term table, signed placements',st,'fourth',[(k,v) for k,v in c.items() if k[0]==4],flush=True)
