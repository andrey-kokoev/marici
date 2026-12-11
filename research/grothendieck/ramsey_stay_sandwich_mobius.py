"""Direction 1: derive conditional hit-type multiplicities without a list of incoming rows.
Both benchmarks have alpha=4. Input only the positive edges and witness grades.
A sparse upper-subset inversion is shared by all old witnesses x for each rooted pair y.
"""
from functools import lru_cache
from collections import Counter
from itertools import combinations
from ramsey_stay_sandwich import minimal,spectrum,PARENTS,independent

class MissMessages:
    def __init__(self,g):
        n=len(g);self.full=(1<<n)-1
        def layer(k):return tuple(sum(1<<i for i in v) for v in combinations(range(n),k) if all(not(g[i]>>j&1) for i,j in combinations(v,2)))
        self.M,self.T,self.Y=map(layer,(4,3,2));self.cost=Counter()
        @lru_cache(None)
        def free(d):
            self.cost['free subgraphs']+=1
            if not d:return 1
            v=d&-d;return free(d^v)+free(d&~(v|g[v.bit_length()-1]))
        # Signed unions enforce that all parent maxima are hit (stay arrow).
        coeff={0:1}
        for m in self.M:
            for u,w in tuple(coeff.items()):coeff[u|m]=coeff.get(u|m,0)-w
        @lru_cache(None)
        def weight(u):
            self.cost['distinct deletion queries']+=1
            return sum(w*free(self.full&~(u|v)) for v,w in coeff.items() if w)
        self.types={}
        for y in self.Y:
            moments={}
            def visit(i,k,u):
                self.cost['moment calls']+=1;c=weight(u)
                if not c:return # all additional misses still have zero weight
                moments[k]=c
                for j in range(i,len(self.T)):visit(j+1,k|1<<j,u|self.T[j])
            visit(0,0,y);self.cost['nonzero moments']+=len(moments)
            exact={}
            for k in sorted(moments,key=int.bit_count,reverse=True):
                c=moments[k]-sum(w for t,w in exact.items() if t&k==k);assert c>=0
                if c:exact[k]=c
            assert sum(exact.values())==weight(y);self.types[y]=exact;self.cost['exact types']+=len(exact)
    def message(self,y,D):
        c=Counter()
        for k,w in self.types[y].items():c[minimal(x&D for j,x in enumerate(self.T) if k>>j&1)]+=w
        return c

if __name__=='__main__':
    for g in PARENTS:
        m=MissMessages(g);hist=spectrum(g,m.message,check=False);print('moment costs:',dict(m.cost),flush=True)
        # Independent verification only. Compare even the raw names and multiplicities,
        # before minimal-trace simplification or final histogram aggregation.
        rows=[s for s in independent(g) if all(s&t for t in m.M)]
        for y,classes in m.types.items():
            assert classes==Counter(sum(1<<j for j,x in enumerate(m.T) if not s&x) for s in rows if not s&y)
        assert hist==spectrum(g)
