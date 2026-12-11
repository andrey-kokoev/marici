"""Group-parametric chronological row decisions. Alphabet is all independent old supports.
No marked old vertex. A residual's stabilizer acts on the next row; propagate each
representative branch result to the named orbit letters with its transporter.
"""
from functools import lru_cache
from itertools import product
from collections import Counter,defaultdict
import argparse,time,tracemalloc

class Step:
    def __init__(self,g,P):
        self.g=g;n=len(g);self.I=[s for s in range(1<<n) if not any(g[i]&s for i in range(n) if s>>i&1)];I=self.I
        self.p=[tuple(I.index(sum(1<<p[i] for i in range(n) if s>>i&1)) for s in I) for p in P];assert len(set(self.p))==len(P)
        self.inv=[self.p.index(tuple(p.index(i) for i in range(len(I)))) for p in self.p];assert self.inv[0]==0 and self.p[0]==tuple(range(len(I)))
        self.nodes=[None,None];self.unique={};self.st=Counter();self.maps={};self.views={};self.M=len(I)
    def node(self,k,ch):
        if len(set(ch))==1:return ch[0]
        key=k,tuple(ch)
        if key not in self.unique:self.unique[key]=len(self.nodes);self.nodes.append(key)
        return self.unique[key]
    def view(self,u,h):
        if u<2 or h==0:return u
        if (u,h) not in self.views:
            k,c=self.nodes[u];inv=self.p[self.inv[h]];self.views[u,h]=self.node(k,[self.view(c[i],h) for i in inv])
        return self.views[u,h]
    def mask(self,b,h):
        if not h:return b
        if (b,h) not in self.maps:self.maps[b,h]=sum(1<<j for i,j in enumerate(self.p[h]) if b>>i&1)
        return self.maps[b,h]
    def child(self,u,k,z):return self.nodes[u][1][z] if u>=2 and self.nodes[u][0]==k else u
    def step(self,s,Q,a):
        d=len(Q)-1;nb=Q[-1];I=self.I
        if not s or any(nb>>i&1 and nb&Q[i] for i in range(d)):return 0,0
        # (remaining slot mask, bad alphabet). A zero slot mask means the prohibition failed.
        V={(1<<d|1<<i,sum(1<<z for z,t in enumerate(I) if t>>v&1)) for i in range(d) if nb>>i&1 for v in range(len(self.g))}
        H={(J|1<<d,sum(1<<z for z,t in enumerate(I) if not t&x)) for J in range(1<<d) if not J&nb and not any(J>>i&1 and Q[i]&J for i in range(d)) for x in I if x.bit_count()==a-J.bit_count()}
        FAIL=((0,0),)
        def norm(R):
            if any(not j for j,b in R):return FAIL
            L={};rest=set()
            for j,b in R:
                if j.bit_count()==1:L[j]=L.get(j,0)|b
                elif b:rest.add((j,b))
            return tuple(sorted(rest|set(L.items())))
        @lru_cache(None)
        def image(R,h):return tuple(sorted((j,self.mask(b,h)) for j,b in R)) if h else R
        def sub(R,k,z):
            if R==FAIL:return R
            bit=1<<k;return norm([(j^bit if j&bit else j,b) for j,b in R if not j&bit or b>>z&1])
        memo={}
        def rec(k,u,v,f):
            if not u or v==FAIL:return 0,0
            if k>d:return (0,1) if f==FAIL else (1,0)
            imgs=[(self.view(u,h),image(v,h),image(f,h)) for h in range(len(self.p))];self.st['group images']+=len(imgs)-1
            base=min(imgs);h=imgs.index(base);key=(k,base)
            if key not in memo:
                self.st['expanded']+=1;uu,vv,ff=base
                # Transport the input stabilizer into the representative frame by testing there.
                stab=[t for t in range(len(self.p)) if (self.view(uu,t),image(vv,t),image(ff,t))==base];self.st['stabilizer checks']+=len(self.p)-1
                outs=[None]*self.M
                for z in range(self.M):
                    if outs[z] is not None:continue
                    self.st['branches']+=1;pairs=rec(k+1,self.child(uu,k,z),sub(vv,k,z),sub(ff,k,z))
                    for t in stab:
                        w=self.p[t][z];out=tuple(self.view(x,t) for x in pairs)
                        assert outs[w] in (None,out);outs[w]=out
                memo[key]=tuple(self.node(k,col) for col in zip(*outs))
            return tuple(self.view(x,self.inv[h]) for x in memo[key])
        out=rec(0,s,norm(V),norm(H));memo.clear();image.cache_clear();return out
    def count(self,u,d):
        @lru_cache(None)
        def f(u,k):
            if u<2:return u*self.M**(d-k)
            i,c=self.nodes[u];return self.M**(i-k)*sum(f(v,i+1) for v in c)
        return f(u,0)

FOUR=(0,'101',0)
def suite(B):
    roots={};a=max(x.bit_count() for x in B.I)
    def visit(Q,path,s,m):
        d=len(path)
        if d>=3:roots[d,m,path]=s
        if d==4:return
        for nb in range(1<<d):
            if d==3 and (m,path,nb)!=FOUR:continue
            qq=tuple(t|(nb>>k&1)<<d for k,t in enumerate(Q))+(nb,);out=B.step(s,qq,a+path.count('1'))
            for i,u in enumerate(out):visit(qq,path+str(i),u,m|(nb<<(d*(d-1)//2)))
    visit((),'',1,0);return roots

def reference(g,I):
    n=len(g);lookup={s:i for i,s in enumerate(I)};out=defaultdict(list)
    def go(d,m,path,sets,word):
        if d>=3:out[d,m,path].append(word)
        if d==4 or d==3 and (m,path)!=FOUR[:2]:return
        a=max(x.bit_count() for x in sets);M=[x for x in sets if x.bit_count()==a]
        for s in sets:
            nb=s>>n
            if d==3 and nb!=FOUR[2]:continue
            go(d+1,m|(nb<<(d*(d-1)//2)),path+str(int(any(not t&s for t in M))),sets+[x|1<<(n+d) for x in sets if not x&s],word+(lookup[s% (1<<n)],))
    go(0,0,'',I,());return out

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--group',type=int,choices=[1,2,14],required=True);p.add_argument('--memory',action='store_true');args=p.parse_args();n=7;g=tuple((1<<((i+1)%n))|(1<<((i-1)%n)) for i in range(n));P=[tuple((k+e*i)%n for i in range(n)) for k in range(n) for e in (1,-1)][:args.group]
    if args.memory:tracemalloc.start()
    start=time.perf_counter();b=Step(g,P);roots=suite(b);counts={k:b.count(v,k[0]) for k,v in roots.items()};tm=time.perf_counter()-start;mem=tracemalloc.get_traced_memory()[1] if args.memory else None
    if args.memory:tracemalloc.stop()
    ref=reference(g,b.I);assert set(ref)<=set(roots)
    for key,u in roots.items():
        assert counts[key]==len(ref[key])
        for w in ref[key]:
            t=u
            for k,z in enumerate(w):t=b.child(t,k,z)
            assert t==1
    print(args.group,len(roots),sum(v for k,v in counts.items() if k[0]==3),[v for k,v in counts.items() if k[0]==4],dict(b.st),len(b.nodes),tm,mem,flush=True)
