"""Cycle row kernel with canonical node pointers (node, orientation mod stabilizer).
Only one child vector per orbit. Count the multiplicity of each destination ignoring
orientation; follow named choices with inverse and forward maps. No view table.
"""
from functools import lru_cache
from collections import Counter
import argparse,time,tracemalloc
from ramsey_group_row_step import Step,suite,reference

class Representatives(Step):
    def __init__(self,g,P):
        super().__init__(g,P);self.K=len(P);self.mul=[[self.p.index(tuple(p[i] for i in q)) for q in self.p] for p in self.p];self.cosets={};self.tables=[None,None]
    def view(self,u,h):
        if u<2 or not h:return u
        i,k=divmod(u,self.K);return i*self.K+self.tables[i][self.mul[h][k]]
    def node(self,k,ch):
        if all(x==ch[0] for x in ch):return ch[0]
        def moved(h):return tuple(self.view(ch[i],h) for i in self.p[self.inv[h]])
        best=tuple(ch);hbest=0;st=[0]
        for h in range(1,self.K):
            v=moved(h)
            if v==best:st.append(h)
            elif v<best:best=v;hbest=h;st=[h]
        key=k,best;i=self.unique.get(key)
        if i is None:
            i=len(self.nodes);self.unique[key]=i;self.nodes.append(key)
            H=tuple(sorted(self.mul[t][self.inv[hbest]] for t in st))
            if H not in self.cosets:self.cosets[H]=tuple(min(self.mul[t][s] for s in H) for t in range(self.K))
            self.tables.append(self.cosets[H])
        return i*self.K+self.tables[i][self.inv[hbest]]
    def child(self,u,k,z):
        if u<2:return u
        i,h=divmod(u,self.K);j,ch=self.nodes[i]
        if j!=k:return u
        return self.view(ch[self.p[self.inv[h]][z]],h)
    def count(self,u,d):
        def dest(v):return v if v<2 else v//self.K
        @lru_cache(None)
        def f(i,k):
            if i<2:return i*self.M**(d-k)
            j,c=self.nodes[i];weights=Counter(map(dest,c));return self.M**(j-k)*sum(w*f(t,j+1) for t,w in weights.items())
        return f(dest(u),0)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--group',type=int,choices=[1,2,14],default=14);p.add_argument('--memory',action='store_true');a=p.parse_args();n=7;g=tuple((1<<((i+1)%n))|(1<<((i-1)%n)) for i in range(n));P=[tuple((k+e*i)%n for i in range(n)) for k in range(n) for e in (1,-1)][:a.group]
    if a.memory:tracemalloc.start()
    t=time.perf_counter();b=Representatives(g,P);roots=suite(b);counts={k:b.count(v,k[0]) for k,v in roots.items()};tm=time.perf_counter()-t;mem=tracemalloc.get_traced_memory()[1] if a.memory else None
    if a.memory:tracemalloc.stop()
    assert not b.views
    ref=reference(g,b.I);assert set(ref)<=set(roots)
    for key,u in roots.items():
        assert counts[key]==len(ref[key])
        for w in ref[key]:
            t=u
            for k,z in enumerate(w):t=b.child(t,k,z)
            assert t==1
    print('group, nodes, coset tables, cached mask images, stats, third and fourth counts, seconds, peak bytes:',a.group,len(b.nodes),len(b.cosets),len(b.maps),b.st,sum(v for k,v in counts.items() if k[0]==3),[v for k,v in counts.items() if k[0]==4],tm,mem)
