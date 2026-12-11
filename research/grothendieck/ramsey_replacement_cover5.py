"""Independent control on hard graphs of orders 16--21 with a five-cover.
Its five-vertex cover must be edgeless: an edge forbids seven of the
sixteen possible neighborhoods of size >=3, leaving at most nine.
"""
from itertools import permutations,combinations
from math import comb
from pathlib import Path
import sys


def run(order=16):
    assert 16<=order<=21
    size=order-5
    types=[s for s in range(32) if s.bit_count()>=3]
    perms=[[sum(1<<p[j] for j in range(5) if t>>j&1) for t in types] for p in permutations(range(5))]
    seen=set();pairs=set();classes=0
    for ids in combinations(range(16),size):
        ns=tuple(types[i] for i in ids)
        if ns in seen:continue
        for p in perms:seen.add(tuple(sorted(p[i] for i in ids)))
        g=[sum(1<<(5+i) for i,r in enumerate(ns) if r>>v&1) for v in range(5)]+list(ns)
        if min(r.bit_count() for r in g)<3 or len(set(g))<order:continue
        # The large subsets of five meet pairwise; every cover vertex is used.
        classes+=1;ind=[0]
        for j,r in enumerate(g):ind.extend([s|1<<j for s in ind if not s&r])
        from functools import lru_cache
        @lru_cache(None)
        def rank(s):
            if not s:return 1
            bit=s&-s;t=s^bit;return rank(t)+rank(t&~g[bit.bit_length()-1])
        full=(1<<order)-1;a=len(ind);pairs.update((a,rank(full^q)) for q in ind);rank.cache_clear()
    assert len(seen)==comb(16,size)
    return classes,pairs


if __name__=='__main__':
    d=Path(sys.argv[1]);order=int(sys.argv[2]) if len(sys.argv)>2 else 16
    classes,ps=run(order);allpairs=len(ps)
    if order in (16,17):
        with (d/('certfull' if order==16 else 'cert')).open() as f:
            for l in f:ps.discard(tuple(map(int,l.split())))
    else:
        import struct
        cert=Path(sys.argv[3]) if len(sys.argv)>3 else d/{18:'b4',19:'b5',20:'cert',21:'cert'}[order]
        with cert.open('rb') as f:
            magic,k,lim=struct.unpack('<III',f.read(12));assert magic==0x52424731 and k==order
            rows=[0]
            for a in range(1,lim+1):
                sz=8*(1+a//64);buf=f.read(sz);assert len(buf)==sz
                rows.append(int.from_bytes(buf,'little'))
            assert not f.read(1)
        ps={(a,b) for a,b in ps if a>lim or (rows[a]>>b)&1}
    if len(sys.argv)>4:
        with Path(sys.argv[4]).open('x') as f:
            for a,b in sorted(ps):f.write(f'{a} {b}\n')
        print(classes,'classes;',allpairs,'pairs;',len(ps),'predicted residual');sys.exit()
    assert ps=={tuple(map(int,l.split())) for l in (d/'targets').read_text().splitlines()}
    print(classes,'classes;',allpairs,'pairs;',len(ps),'outside seed: exactly the residual from geng')
