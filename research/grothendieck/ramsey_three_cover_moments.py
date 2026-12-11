"""All-negative new triple. Compute the population of every named finish set
without enumerating ordered prefix pairs. Invert common-finish moments.
"""
from collections import Counter
from functools import lru_cache, reduce
from ramsey_three_cover_levels import parents,rows


def populations(g):
    a,R=rows(g);I=[v for v,b in R if not b];m=len(I);full=(1<<m)-1
    def avoiding(x):return sum(1<<i for i,s in enumerate(I) if not x&s)
    B=[avoiding(x) for x,_ in R if x.bit_count()==a-1]
    C=[avoiding(x) for x,_ in R if x.bit_count()==a-2]
    @lru_cache(None)
    def squares(d,extra):
        bad={d&b for b in B}|{d&c for i,c in enumerate(C) if extra>>i&1};bad.discard(0)
        bad=[b for b in bad if not any(b!=h and b&h==b for h in bad)]
        coeff={d:1}
        for b in bad:
            for h,k in list(coeff.items()):
                j=h&b
                if j:coeff[j]=coeff.get(j,0)-k
        return sum(k*h.bit_count()**2 for h,k in coeff.items())
    restrictions=[(sum(1<<j for j,c in enumerate(C) if c>>i&1),
                   full^reduce(int.__or__,(b for b in B if b>>i&1),0)) for i in range(m)]
    moments=[0]*(1<<m)
    def visit(i,w,d,extra):
        if not d:return
        if i==m:moments[w]=squares(d,extra);return
        c,b=restrictions[i];visit(i+1,w,d,extra);visit(i+1,w|(1<<i),d&b,extra|c)
    visit(0,0,full,0)
    for i in range(m):
        bit=1<<i
        for base in range(0,1<<m,2*bit):
            for j in range(base,base+bit):moments[j]-=moments[j+bit]
    assert min(moments)>=0
    return Counter({w:k for w,k in enumerate(moments) if k})

if __name__=='__main__':
    from ramsey_three_cover_fibers import probe
    for g in parents():
        N=populations(g);_,_,pairs=probe(g);assert N==Counter(pairs.values());print('size: [classes,prefixes]',{i:(sum(w.bit_count()==i for w in N),sum(k for w,k in N.items() if w.bit_count()==i)) for i in sorted({w.bit_count() for w in N})})
