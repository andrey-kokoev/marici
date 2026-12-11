"""Verify explicit positive certificates for all uncovered pairs from 128 shards."""
from pathlib import Path
from argparse import ArgumentParser
from collections import Counter


def verify(g6,s,t,p,target=15):
    n=ord(g6[0])-63;bits=[(ord(c)-63)>>i&1 for c in g6[1:] for i in reversed(range(6))]
    g=[0]*n;j=0
    for v in range(n):
        for u in range(v):
            if bits[j]:g[u]|=1<<v;g[v]|=1<<u
            j+=1
    assert s<1<<n
    if t==-1:
        g.extend([s|(2<<n),1<<n]);t=1
    else:g.extend([s]*t)
    for v in range(n):
        if s>>v&1:g[v]|=((1<<t)-1)<<n
    assert len(g)<=target and p<1<<len(g)
    assert all(not(g[v]&g[u]) for v,r in enumerate(g) for u in range(v) if r>>u&1)
    assert len(g)<target or len(set(g))<target or min(r.bit_count() for r in g)<=2
    ind=[0]
    for v,r in enumerate(g):ind.extend([z|(1<<v) for z in ind if not r&z])
    assert p in ind
    return len(ind),sum(not z&p for z in ind),len(g)


def main():
    p=ArgumentParser();p.add_argument('directory',type=Path);d=p.parse_args().directory
    targets=set()
    for i in range(128):
        targets.update(tuple(map(int,l.split())) for l in (d/'ex'/f'r{i}').read_text().splitlines())
    found=set();sizes=Counter()
    for l in (d/'w1').read_text().splitlines():
        a,b,g,s,t,q=l.split();x,y,n=verify(g,int(s),int(t),int(q))
        assert (x,y)==(int(a),int(b));found.add((x,y));sizes[n]+=1
    assert targets==found
    print('uncovered by seed:',len(targets),'verified witnesses:',len(found),'orders:',sorted(sizes.items()))


if __name__=='__main__':main()
