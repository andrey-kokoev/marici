"""Audit witness rows, then find a small (not necessarily minimum) dictionary."""
from collections import defaultdict,Counter
from itertools import product
from pathlib import Path
import sys
from ramsey_replacement_twentyone import signatures


def graph(c,m):
    types=[w for w,v in enumerate(m) for _ in range(v)]
    full=(1<<c)-1
    return [sum(1<<(c+j) for j,w in enumerate(types) if not w>>v&1) for v in range(c)]+[full^w for w in types]


def audit(c,m,rows):
    assert len(m)==1<<c and sum(m)==16 and min(m)>=0 and c<=4
    g=graph(c,m);ind=[0]
    for v,r in enumerate(g):ind.extend([s|1<<v for s in ind if not s&r])
    tests=set(ind);assert len(ind)==65732
    for b,i,p in rows:
        q=i|(p<<c);assert q in tests and sum(not(s&q) for s in ind)==b


def spectrum(c,m):
    # Choose an inside deletion and then the deletion count for each compatible
    # outside type. Equal-type vertices are interchangeable.
    ans=set();ws=[w for w,n in enumerate(m) if n]
    for i in range(1<<c):
        parts=[tuple(j for j,w in enumerate(ws) if t&~w==0) for t in range(1<<c) if not t&i]
        for retained in product(*(range(m[w]+1) if i&~w==0 else (m[w],) for w in ws)):
            ans.add(sum(1<<sum(retained[j] for j in js) for js in parts))
    return ans


def main(path):
    a,bs=signatures();keys=defaultdict(list);seen=set()
    for line in Path(path).read_text().splitlines():
        x,b,c,*m,i,p=map(int,line.split());assert x==a and b not in seen;seen.add(b);keys[c,tuple(m)].append((b,i,p))
    assert seen==set(bs);spec={}
    for (c,m),rows in keys.items():
        audit(c,m,rows);spec[c,m]=spectrum(c,m)&seen
    print('verified:',Counter({c:sum(len(rs) for (k,m),rs in keys.items() if k==c) for c in range(2,5)}))
    left=seen.copy();used=[]
    while left:
        key=max(spec,key=lambda k:len(spec[k]&left));new=spec[key]&left;assert new
        used.append(key);print('new targets',len(new),'of',len(spec[key]),'from',key);left-=new
    print('dictionary size',len(used))


if __name__=='__main__':main(sys.argv[1])
