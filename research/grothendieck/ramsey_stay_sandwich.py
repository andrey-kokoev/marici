"""Stay / exactly one rooted witness. Separate a parent-side incoming-row message
from the local coverage tests. Count future placements by S3 orbits, not named triples.
"""
from collections import Counter
from itertools import combinations,product
from math import comb
from ramsey_local_witness_weights import PARENTS,verify,independent


def minimal(masks):
    z=set(masks);return tuple(sorted(x for x in z if not any(t!=x and t&x==t for t in z)))

def spectrum(g,raw_message=None,check=True):
    n=len(g);I=independent(g) if raw_message is None else []
    def layer(k):return [sum(1<<i for i in c) for c in combinations(range(n),k) if all(not(g[i]>>j&1) for i,j in combinations(c,2))]
    M,T,Y=map(layer,(4,3,2))
    rows=[s for s in I if all(s&m for m in M)] if raw_message is None else None;full=(1<<n)-1;hist=Counter();orbits=Counter();raw=Counter();msg_sizes=Counter();cache={};witnesspairs=0
    for x,y in product(T,Y):
        # x is old; root+y is the other triple. Incoming S must miss y.
        D=full^(x|y);sites=[i for i in range(n) if D>>i&1];outer=minimal(m&D for m in M)
        if 0 in outer:continue
        msg=(Counter(minimal(t&D for t in T if not t&s) for s in rows if not s&y)
             if raw_message is None else raw_message(y,D))
        # If an old or a smaller trace is already required, drop implied tests.
        cooked=Counter()
        for tests,w in msg.items():
            tests=minimal(outer+tests)
            if 0 not in tests:cooked[tuple(t for t in tests if t not in outer)]+=w
        msg=tuple(sorted(cooked.items()));msg_sizes[len(msg)]+=1
        # The following evaluation takes no inputs on the removed vertices.
        key=(D,outer,msg);witnesspairs+=1
        if key not in cache:
            counts=Counter();cs=Counter()
            def visit(k,cells,mul):
                if k==len(sites):
                    def hit(z):return sum(c for s,c in cells if z&s)>=2
                    if all(map(hit,outer)):
                        mid=sum(w for tests,w in msg if all(map(hit,tests)))
                        counts[mid]+=mul;cs[mid]+=1
                    return
                i=sites[k]
                for xs in product(*(range(1 if g[i]&s else c+1) for s,c in cells)):
                    new=[];m=mul
                    for (s,c),v in zip(cells,xs):
                        if v:new.append((s|(1<<i),v));m*=comb(c,v)
                        if v<c:new.append((s,c-v))
                    visit(k+1,new,m)
            visit(0,[(0,3)],1);cache[key]=counts,cs
        a,b=cache[key];hist.update(a);orbits.update(b);raw[sum(w*v for w,v in a.items())]+=1
    if check:assert sum(w*z for w,z in hist.items())==verify(g)[4,1]
    print('rows',len(rows) if rows is not None else 'not used','witness pairs',len(T)*len(Y),'outer nonempty',witnesspairs,'unique queries',len(cache),'message sizes',sorted(msg_sizes.items()),'middle weight histogram',sorted(hist.items()),'orbits',sum(orbits.values()))
    return hist

if __name__=='__main__':
    a,b=map(spectrum,PARENTS);print('A-B by weight',[(k,k*(a[k]-b[k])) for k in sorted(a|b) if k]);print('sums',[sum(k*v for k,v in z.items()) for z in (a,b)])
