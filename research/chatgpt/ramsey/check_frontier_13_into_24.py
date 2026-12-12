"""Run with the path to McKay's r45_24.g6. Catalogue test, not a local move."""
from itertools import combinations
from sys import argv
from check_frontier_local_writes import write_step


def decode(s):
    assert s[0]=='W' and len(s)==47
    bits=''.join(f'{ord(c)-63:06b}' for c in s[1:])
    g=[set() for _ in range(24)]
    for (i,j),b in zip(((i,j) for j in range(24) for i in range(j)),bits):
        if b=='1':g[i].add(j);g[j].add(i)
    return g


def embed(p,g,m=()):
    if len(m)==13:return m
    for v in range(24):
        if v not in m and all((w in g[v])==(j in p[len(m)]) for j,w in enumerate(m)):
            r=embed(p,g,m+(v,))
            if r:return r


if __name__=='__main__':
    mark=(0,1);p={i:{(i+1)%5,(i-1)%5} for i in range(5)}
    for tag,k,n in [(None,4,8),(5,5,13)]:
        p,stats=write_step(p,mark,tag,k,n);assert stats[-1]==0
    with open(argv[1]) as f:
        for number,line in enumerate(f,1):
            g=decode(line.strip());m=embed(p,g)
            if not m:continue
            order=m+tuple(sorted(set(range(24))-set(m)))
            assert all((j in p[i])==(order[j] in g[order[i]]) for i,j in combinations(range(13),2))
            for k,sign in [(4,True),(5,False)]:
                assert not any(all((j in g[i])==sign for i,j in combinations(q,2)) for q in combinations(range(24),k))
            print('one-based record',number,line.strip(),'order',order);break
        else:print('no induced embedding')
