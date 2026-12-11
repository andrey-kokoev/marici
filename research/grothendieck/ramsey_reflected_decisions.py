"""Paired old-label decisions on P8, slot roles fixed. Reflection canonizes the
residual BEFORE branching. Signed pointers transport the orientation of later choices.
"""
from functools import lru_cache
from time import perf_counter
from collections import Counter
from ramsey_peak_shared_gate import Diagram,I
from ramsey_orbit_arrow_step import check_fourth

ORDER=(0,7,1,6,2,5,3,4);SW=(0,2,1,3);EVEN=0x55555555

def flipbits(x):return ((x&EVEN)<<1)|((x>>1)&EVEN)
def canon(cl):return tuple(sorted(set(cl))) if 0 not in cl else (0,)

class Blocks:
    def __init__(self,sym):
        self.sym=sym;self.nodes=[None,None];self.unique={};self.fixed={0,1};self.stats=Counter()
    def flip(self,u):return u if abs(u) in self.fixed else -u
    def mk(self,k,ch):
        if len(set(ch))==1:return ch[0]
        r=tuple(self.flip(ch[z]) for z in SW) if self.sym else ch
        key=(k,min(ch,r));u=self.unique.get(key)
        if u is None:
            u=len(self.nodes);self.nodes.append(key);self.unique[key]=u
            if ch==r:self.fixed.add(u)
        return u if ch<=r else -u
    def child(self,u,k,z):
        if abs(u)<2:return u
        j,cs=self.nodes[abs(u)]
        if j!=k:return u
        return cs[z] if u>0 else self.flip(cs[SW[z]])
    def step(self,root,Q,a):
        j=len(Q)-1;nb=Q[-1];end=4*len(Q)
        def bit(k,i):return 1<<(8*k+ORDER.index(i))
        V=canon([bit(j,i)|bit(j,i+1) for i in range(7)]+[bit(j,i)|bit(k,i) for k in range(j) if nb>>k&1 for i in range(8)])
        H=canon([sum(bit(k,i) for k in range(j+1) if (J|(1<<j))>>k&1 for i in range(8) if x>>i&1) for x in I for J in range(1<<j) if J.bit_count()==a-x.bit_count() and not J&nb and not any(J>>k&1 and J&Q[k] for k in range(j))]);assert not any(nb>>k&1 and nb&Q[k] for k in range(j))
        @lru_cache(None)
        def mir(cs):return tuple(sorted(map(flipbits,cs)))
        @lru_cache(None)
        def trim(cs,z):return canon([x>>2 for x in cs if not x&z])
        memo={}
        def rec(k,u,v,h):
            if not u or v==(0,):return (0,0)
            if k==end:return (1,0) if not h else (0,1)
            t=u,v,h;ft=(self.flip(u),mir(v),mir(h)) if self.sym else t;rev=t>ft
            if rev:u,v,h=ft
            key=k,u,v,h
            if key not in memo:
                self.stats['expansions']+=1;same=self.sym and t==ft;res=[None]*4
                for z in ((0,1,3) if same else range(4)):
                    self.stats['branches']+=1;res[z]=rec(k+1,self.child(u,k,z),trim(v,3^z),trim(h,z))
                if same:res[2]=tuple(map(self.flip,res[1]))
                memo[key]=tuple(self.mk(k,tuple(col)) for col in zip(*res))
            out=memo[key];return tuple(map(self.flip,out)) if rev else out
        ans=rec(0,root,V,H);mir.cache_clear();trim.cache_clear();memo.clear();return ans
    def count(self,u,d):
        @lru_cache(None)
        def f(u,k):
            if u<2:return u*4**(4*d-k)
            j,ch=self.nodes[u];return 4**(j-k)*sum(f(abs(z),j+1) for z in ch)
        return f(abs(u),0)

def run(engine,variant,trace=False):
    import tracemalloc
    if trace:tracemalloc.start()
    b=Diagram() if engine=='bits' else Blocks(engine=='orbit');root=1;grade=4;t=perf_counter();counts=[]
    for d,(q,pick) in enumerate(variant,1):
        out=b.step(root,q,grade)[0] if engine=='bits' else b.step(root,q,grade)
        counts.append(tuple(b.count(u,d) for u in out));root=out[pick];grade+=pick
    elapsed=perf_counter()-t;mem=tracemalloc.get_traced_memory()[1] if trace else 0
    if trace:tracemalloc.stop()
    print(engine,'counts',counts,'arena',len(b.nodes),'work',b.ops if engine=='bits' else dict(b.stats),'seconds',round(elapsed,4),'peak_bytes',mem,flush=True)
    return counts

def verify_named(case):
    # Verification only: convert each oriented block output into the baseline's
    # variable order and compare canonical Boolean functions on ALL assignments.
    B=Diagram();C=Blocks(True);s=t=1;a=4
    def mux(bit,l,h):return B.either(B.both(B.neg(bit),l),B.both(bit,h))
    @lru_cache(None)
    def lift(u):
        if abs(u)<2:return u
        k,_=C.nodes[abs(u)];j,p=divmod(k,4);x=B.bit(j,p);y=B.bit(j,7-p)
        ch=[lift(C.child(u,k,z)) for z in range(4)]
        return mux(x,mux(y,ch[0],ch[2]),mux(y,ch[1],ch[3]))
    for q,pick in case:
        left=B.step(s,q,a)[0];right=C.step(t,q,a);assert tuple(map(lift,right))==left
        s=left[pick];t=right[pick];a+=pick

if __name__=='__main__':
    import sys
    base=[((0,),0),((0,0),0)];peak=base+[((0,0,0),0),((8,8,8,7),0)];asym=[((0,),0),((0,0),1)]
    for case,expect in [(peak,(0,174)),(asym+[((4,0,1),0)],(11488,6336)),(asym+[((0,4,2),0)],(25041,0))]:
        c=[run(e,case,'--memory' in sys.argv) for e in ('bits','blocks','orbit')];assert c[0]==c[1]==c[2] and c[0][-1]==expect
        verify_named(case)
