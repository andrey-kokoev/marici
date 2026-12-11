"""Root-free summary: the degree-marked independent-deletion polynomial deck.
Step(s) emits the child's deck using only old independent sets and named support s.
Check against every deletion/restoration and compare outgoing polynomial classes.
"""
from collections import Counter,defaultdict
from functools import lru_cache
from ramsey_parent_kernel_probe import rows,extend,edges,canonical

class Source:
    def __init__(self,g):
        self.I=tuple(s for s,_ in rows(g)[1]);self.a=max(s.bit_count() for s in self.I)
        @lru_cache(None)
        def poly(u):
            c=[0]*(self.a+1)
            for x in self.I:
                if not x&u:c[x.bit_count()]+=1
            while not c[-1]:c.pop()
            return tuple(c)
        self.poly=poly
    def deck(self):return Counter((s.bit_count(),self.poly(s)) for s in self.I)
    def child(self,s):
        assert s in self.I;d=Counter()
        for t in self.I:
            p=self.poly(t);q=self.poly(s|t);d[t.bit_count(),add(p,q)]+=1
            if not s&t:d[t.bit_count()+1,p]+=1
        return d

def add(p,q):
    r=[0]*max(len(p),1+len(q))
    for i,v in enumerate(p):r[i]+=v
    for i,v in enumerate(q):r[i+1]+=v
    return tuple(r)

def outgoing(deck):
    p=next(q for (k,q) in deck if k==0)
    out=Counter()
    for (k,q),w in deck.items():
        child=add(p,q);out[k,len(child)-len(p),child]+=w
    return out

def delete(g,i):
    def drop(s):return (s&((1<<i)-1))|((s>>(i+1))<<i)
    return tuple(drop(row) for j,row in enumerate(g) if j!=i),drop(g[i])


def main(end=7):
    level=[()];first=True
    for n in range(end+1):
        polys=defaultdict(list);decks=set();routes=tw=0
        for g in level:
            src=Source(g);p=src.poly(0);D=src.deck();K=outgoing(D);polys[p].append((g,K));decks.add(tuple(sorted(D.items())))
            # Fresh one-label successors are independent verification only.
            truth=Counter()
            for s in src.I:
                q=Source(extend(g,s)).poly(0);truth[s.bit_count(),len(q)-len(p),q]+=1
            assert truth==K
            for i in range(n):
                h,s=delete(g,i);assert Source(h).child(s)==D;routes+=1
            tw+=len(set(g))==n
        print('n, shapes, polynomial classes, deck classes, rebase routes, no equal neighborhoods:',n,len(level),len(polys),len(decks),routes,tw,flush=True)
        for p,group in polys.items():
            if not first:break
            g,K=group[0]
            for h,J in group[1:]:
                if J!=K:
                    k=next(k for k in sorted(K|J) if K[k]!=J[k]);print('first polynomial failure',edges(g),edges(h),'P',p,'target',k,'counts',K[k],J[k],flush=True);first=False;break
        if n<end:level=sorted({canonical(extend(g,s)) for g in level for s,_ in rows(g)[1]})

if __name__=='__main__':main()
