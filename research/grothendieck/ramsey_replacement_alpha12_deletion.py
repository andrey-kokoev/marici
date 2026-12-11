"""Test the proposed 8030 deletion bound. Optional argument: production run19/b5."""
from itertools import combinations
from pathlib import Path
import hashlib, struct, sys


def verify(cert=None):
    # Hubs 0..4, special vertices x=5 and y=6, independent outside vertices 7..18.
    triples=list(combinations(range(5),3)); types=triples+[(1,2,5),(0,2,6)]
    edges=[(0,5),(5,6),(6,1)]+[(u,7+j) for j,t in enumerate(types) for u in t]
    adj=[0]*19
    for u,v in edges:
        adj[u]|=1<<v;adj[v]|=1<<u
    assert len(set(adj))==19 and min(t.bit_count() for t in adj)==3
    assert all(not(adj[u]&adj[v]) for u,v in edges)
    reached=1
    for _ in adj:
        for v,t in enumerate(adj):
            if reached>>v&1:reached|=t
    assert reached==2**19-1
    # A matching of size seven gives alpha<=12, and the outside side attains it.
    partners=[7+triples.index(tuple(sorted(((j+0)%5,(j+1)%5,(j+2)%5)))) for j in range(5)]+[17,18]
    assert len(set(partners))==7 and all(adj[u]>>v&1 for u,v in enumerate(partners))
    ind=[0]
    for v,t in enumerate(adj):ind.extend([s|1<<v for s in ind if not s&t])
    v=2; a=len(ind); b=sum(not s&(1<<v) for s in ind)
    assert max(map(int.bit_count,ind))==12 and (a,b)==(8724,8637)
    print(f'alpha=12; i(G)={a}; deleting hub {v} leaves {b}; extension increment {a-b}')
    if cert:
        raw=cert.read_bytes();assert hashlib.sha256(raw).hexdigest()=='1dda3fe6a2bccecfb0144e4cad6fc89da8d82d8accaff801c6fd41e091714b68'
        assert struct.unpack_from('<III',raw)==(0x52424731,19,14000)
        pos=12+8*sum(1+j//64 for j in range(1,a)); size=8*(1+a//64)
        row=raw[pos:pos+size];assert len(row)==size and not any(row)
        print(f'production b5 row {a}: zero uncovered bits')


if __name__=='__main__':verify(Path(sys.argv[1]) if len(sys.argv)>1 else None)
