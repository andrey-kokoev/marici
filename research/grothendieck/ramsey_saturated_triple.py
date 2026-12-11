"""Exact triple losses by support classes. Replay: python ramsey_saturated_triple.py."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import comb

from ramsey_fixed_outside_series import outside_graphs
from ramsey_minimal_hall_layer import matching_dp


def multiplicity(cols, edges):
    """All singleton and pair tests pass. Every triple belongs to one arm pair."""
    singles={}; doubles=Counter()
    for v,s in enumerate(cols):
        if s.bit_count()==1:
            if s in singles: return 0
            singles[s]=v
        elif s.bit_count()==2: doubles[s]+=1
        elif not s: return 0
    count=0
    for s,d in doubles.items():
        i=s & -s; j=s^i
        count+=comb(d,3)+comb(d,2)*((i in singles)+(j in singles))
        if i in singles and j in singles and (1<<singles[i]|1<<singles[j]) not in edges:
            count+=d
    return count


@lru_cache(None)
def possible(a,k):
    low=[s for s in range(1,1<<a) if s.bit_count()<=2]
    return [ss for ss in product(low,repeat=k) if multiplicity(ss,set())]


def graph_hist(ind, m, a):
    """Positive count on fixed outside graph; enumerate supports <=2 only."""
    full=(1<<m)-1
    edges=set(s for s in range(full+1) if s.bit_count()==2 and s not in ind)
    hist=Counter()
    for mask in range(full+1):
        vertices=[v for v in range(m) if mask>>v&1]
        if len(vertices)<3: continue
        restricted={(1<<i)|(1<<j) for i,j in combinations(range(len(vertices)),2) if (1<<vertices[i]|1<<vertices[j]) in edges}
        for ss in possible(a,len(vertices)):
            cols=[0]*m
            for v,s in zip(vertices,ss): cols[v]=s
            mult=multiplicity(ss,restricted)
            if not mult: continue
            rows=[sum(1<<v for v in vertices if cols[v]>>i&1) for i in range(a)]
            if any(r not in ind for r in rows): continue
            rem=full^mask
            if not rem: hist[mult]+=1;continue
            states={(0,0,0):1}
            for r in rows:
                nxt=Counter()
                for s in ind:
                    if s&mask or (r|s) not in ind: continue
                    for (one,two,three),n in states.items():
                        nxt[one|s,two|(one&s),three|(two&s)]+=n
                states=nxt
            hist[mult]+=states.get((rem,rem,rem),0)
    return hist


def four_coefficients():
    # Four low columns, grouped by size t of the used row set. Graphs may
    # only have edges between disjoint columns. Count triangles explicitly.
    result=Counter();hist=Counter()
    inds=list(outside_graphs(4))
    for t in (2,3,4):
        low=[s for s in range(1,1<<t) if s.bit_count()<=2]
        for cols in product(low,repeat=4):
            if cols[0]|cols[1]|cols[2]|cols[3]!=(1<<t)-1: continue
            if not multiplicity(cols,set()): continue
            rows=[sum(1<<v for v,s in enumerate(cols) if s>>i&1) for i in range(t)]
            for ind in inds:
                if not all(r in ind for r in rows): continue
                w=multiplicity(cols,{s for s in range(16) if s.bit_count()==2 and s not in ind})
                if w: result[t]+=1; hist[t,w]+=1
    # Three low columns: enumerate the failed triple's supports on two rows.
    ext=Counter()
    for cols in product((1,2,3),repeat=3):
        if not multiplicity(cols,set()): continue
        for s in range(4):
            # Fourth vertex picks the shown subset of the two marked rows.
            ext[s.bit_count()]+=2**sum(not c&s for c in cols)
    return result,hist,ext


def four(a, low, ext):
    # Exactly one high column needs at least 3-|s| further rows.
    if a<2: return 0
    return sum(n*comb(a,t) for t,n in low.items())+4*comb(a,2)*sum(n*(2**(a-2)-sum(comb(a-2,i) for i in range(3-j))) for j,n in ext.items())


if __name__=='__main__':
    low,hist,ext=four_coefficients()
    print('Four low columns, by used rows and witnesses:',sorted(hist.items()))
    print('Three low columns, extension weights:',sorted(ext.items()))
    for m,a in [(3,4),(4,5),(4,6)]:
        tally=Counter()
        for ind in outside_graphs(m):
            h=graph_hist(ind,m,a)
            check=matching_dp(ind,a,m)
            assert sum(h.values())==check[2]-check[3]
            tally.update(h)
        n=sum(tally.values());print(m,a,n,sorted(tally.items()))
        if m==4:
            assert n==four(a,low,ext)==comb(a,2)*(644*2**(a-2)-611)
            assert tally[2]==12*comb(a,2) and tally[4]==21*comb(a,2)
    print('m=4, a=7:',four(7,low,ext))
