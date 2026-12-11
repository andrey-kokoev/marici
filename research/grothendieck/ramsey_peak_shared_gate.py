"""P8 peak: two stays, all three new pairs negative. A fourth label links to all three.
Same live Boolean diagram type in and out. Factor all tests with the same newest-arm miss.
"""
from functools import reduce,lru_cache
from time import perf_counter
from ramsey_orbit_arrow_step import I,N,extend,check_fourth

class Diagram:
    def __init__(self):self.nodes=[(32,0,0),(32,1,1)];self.idx={};self.ops=0
    def mk(self,i,l,h):
        if l==h:return l
        key=i,l,h
        if key not in self.idx:self.idx[key]=len(self.nodes);self.nodes.append(key)
        return self.idx[key]
    @lru_cache(None)
    def neg(self,x):
        self.ops+=1
        if x<2:return 1-x
        i,l,h=self.nodes[x];return self.mk(i,self.neg(l),self.neg(h))
    @lru_cache(None)
    def both(self,x,y):
        self.ops+=1
        if x==0 or y==0:return 0
        if x==1 or x==y:return y
        if y==1:return x
        i,l,h=self.nodes[x];j,a,b=self.nodes[y];k=min(i,j)
        return self.mk(k,self.both(l if i==k else x,a if j==k else y),self.both(h if i==k else x,b if j==k else y))
    def either(self,x,y):return self.neg(self.both(self.neg(x),self.neg(y)))
    def bit(self,j,i):return self.mk(8*j+i,0,1)
    @lru_cache(None)
    def miss(self,j,x):return reduce(self.both,(self.neg(self.bit(j,i)) for i in range(N) if x>>i&1),1)
    def step(self,s,Q,a,factor=True):
        j=len(Q)-1;nb=Q[-1];assert not any(nb>>i&1 and nb&Q[i] for i in range(j))
        for i in range(N-1):s=self.both(s,self.neg(self.both(self.bit(j,i),self.bit(j,i+1))))
        for k in range(j):
            if nb>>k&1:
                for i in range(N):s=self.both(s,self.neg(self.both(self.bit(j,i),self.bit(k,i))))
        legal=s;groups=tests=0
        for x in sorted(I,key=lambda x:-x.bit_count()):
            Z=[J for J in range(1<<j) if J.bit_count()==a-x.bit_count() and not J&nb and not any(J>>k&1 and J&Q[k] for k in range(j))]
            if not Z:continue
            groups+=1;tests+=len(Z);bad=0
            for J in Z:
                v=reduce(self.both,(self.miss(k,x) for k in range(j) if J>>k&1),1)
                if factor:bad=self.either(bad,v)
                else:s=self.both(s,self.neg(self.both(self.miss(j,x),v)))
            if factor:s=self.both(s,self.neg(self.both(self.miss(j,x),bad)))
        return (s,self.both(legal,self.neg(s))),groups,tests
    def count(self,s,d):
        @lru_cache(None)
        def f(v,i):
            if v<2:return v<<(8*d-i)
            k,l,h=self.nodes[v];return (f(l,k+1)+f(h,k+1))<<(k-i)
        return f(s,0)
    def reachable(self,roots):
        seen=set();todo=list(roots)
        while todo:
            v=todo.pop()
            if v in seen or v<2:continue
            seen.add(v);todo.extend(self.nodes[v][1:])
        return len(seen)

def run(factor):
    B=Diagram();s=1
    for q in [(0,),(0,0)]:s=B.step(s,q,4,factor)[0][0]
    for d,q in [(3,(0,0,0)),(4,(8,8,8,7))]:
        t=perf_counter();ops=B.ops;out,groups,tests=B.step(s,q,4,factor);ns=[B.count(v,d) for v in out]
        print('shared',factor,'depth',d,'groups/tests',groups,tests,'counts',ns,'output nodes',B.reachable(out),'arena nodes',len(B.nodes),'new apply misses',B.ops-ops,'seconds',round(perf_counter()-t,3),flush=True)
        if d==3:assert ns==[78,4432]
        else:
            ref=check_fourth(0,'000');assert ns==[ref[4,56,'000'+k] for k in '01']
        s=out[0]

if __name__=='__main__':
    for factor in (False,True):run(factor)
    import sys
    if '--orbit-baseline' in sys.argv:
        s={(0,0):1}
        for d,q in enumerate([(0,),(0,0),(0,0,0),(8,8,8,7)]):
            stats=[0,0];t=perf_counter();out=extend(s,q,4,'0'*d,stats)
            print('orbit depth',d+1,'peak terms / placements',stats,'output terms',list(map(len,out)),'seconds',round(perf_counter()-t,3),flush=True);s=out[0]
