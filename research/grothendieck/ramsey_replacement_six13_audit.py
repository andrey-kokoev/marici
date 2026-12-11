"""Verify cover-lookup witnesses by direct independent-set recursion and hard sources by adjacency.
Usage: ... audit COVERS [SOURCES] (require every source pair to have a strictly smaller witness).
"""
from pathlib import Path
from functools import lru_cache
from collections import Counter
from itertools import chain,repeat
from ramsey_replacement_six13_verify import incidence
import sys


def counts(g,p):
    n=len(g);full=(1<<n)-1;assert 0<=p<=full
    for i,r in enumerate(g):
        assert 0<=r<=full and not(r>>i&1) and not(p>>i&1 and p&r)
        for j,s in enumerate(g):assert (r>>j&1)==(s>>i&1) and not(r>>j&1 and r&s)
    @lru_cache(None)
    def rank(s):
        if not s:return 1
        u=(s&-s).bit_length()-1;t=s^(1<<u)
        return rank(t)+rank(t&~g[u])
    t=rank(full),rank(full^p);rank.cache_clear();return t


def audit(path):
    found={}
    for line in path.read_text().splitlines():
        a,b,inv,c,r,*m,i,p=map(int,line.split());assert len(m)==1<<c and min(m)>=0 and sum(m)==r and inv in (0,1) and 0<=i<1<<c and 0<=p<1<<r
        g=incidence(c,chain.from_iterable(repeat(w,v) for w,v in enumerate(m)));q=i|(p<<c)
        if inv:
            assert counts(g,q)==(b,a-b);v=len(g)
            for j in range(v):
                if q>>j&1:g[j]|=1<<v
            g.append(q);q=1<<v
        assert counts(g,q)==(a,b) and len(g)<19
        found[a,b]=min(found.get((a,b),19),len(g))
    return found


def sources(path):
    found=set()
    for line in path.read_text().splitlines():
        a,b,p,*ws=map(int,line.split());assert len(set(ws))==len(ws)==13 and all(0<=w<64 and w.bit_count()<=3 for w in ws) and 0<=p<64
        g=incidence(6,ws);assert len(set(g))==19 and min(r.bit_count() for r in g)>=3 and counts(g,p)==(a,b)
        found.add((a,b))
    return found


if __name__=='__main__':
    w=audit(Path(sys.argv[1]));print('verified smaller:',len(w),Counter(w.values()))
    if len(sys.argv)>2:
        s=sources(Path(sys.argv[2]));print('verified sources:',len(s),'missing:',len(s-w.keys()));assert s<=w.keys()
