"""Two unlinked roots with three common partners. Enumerate on the 12 sites
missed by both, not the 16-site single-root catalogue. Ordered side positions
are immaterial within each triple; allow repeated contacts."""
from itertools import combinations_with_replacement as triples,combinations
from collections import Counter,defaultdict
from ramsey_uniform_miss_rule import levels,parents

def test(g):
 n=len(g);assert n==12;e=sum(v.bit_count() for v in g)//2;I=[s for s in range(1<<n) if all(not s&g[i] for i in range(n) if s>>i&1)];R=[s for s in I if 2<=s.bit_count()<=4];F=[s for s in R if s.bit_count()==4];T=[s for s in R if s.bit_count()==3];h={s:sum(1<<i for i,q in enumerate(F) if not s&q) for s in R};t={s:sum(1<<i for i,q in enumerate(T) if not s&q) for s in R};W={s:sum(1<<(4*i) for i in range(n) if s>>i&1) for s in R};target=sum((6-g[i].bit_count())<<(4*i) for i in range(n));X=[]
 for a,b,c in triples(R,3):
    if sum(s.bit_count() for s in (a,b,c))!=30-e or h[a]&h[b] or h[a]&h[c] or h[b]&h[c] or t[a]&t[b]&t[c]:continue
    X.append((a,b,c))
 C=defaultdict(list)
 for r in triples(F,3):C[sum(W[s] for s in r)].append(r)
 counts=Counter();counts['halves']=len(X)
 for x,y in triples(X,2):
    for c in C.get(target-sum(W[s] for s in x+y),[]):
        counts['degrees']+=1
        # Can the two exclusive sides link with the required degrees? Every
        # such link needs disjoint Z contacts (else a triangle).
        masks=[[(5-s.bit_count(),p) for p in range(8) if p.bit_count()==5-s.bit_count() and all(not s&y[j] for j in range(3) if p>>j&1)] for s in x];from itertools import product
        for rr in product(*masks):
            if not all(sum(p>>j&1 for _,p in rr)==5-y[j].bit_count() for j in range(3)):continue
            counts['cross']+=1
            # Both six-site neighborhoods c+x and c+y are unlinked.
            if any(sum(not(s&q) for s in side)>6-q.bit_count() for side in (c+x,c+y) for q in I):continue
            counts['residual']+=1
 return counts
if __name__=='__main__':
 totals=Counter();L=levels();assert [sum(v.bit_count() for v in g)//2 for g in parents(13,L)]==[26]
 for g in parents(12,L):totals+=test(g)
 print(totals);assert totals['residual']==0
