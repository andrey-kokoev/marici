"""Independently reconstruct the surviving hard source and check its replacement."""
from pathlib import Path
import sys, struct, hashlib
from ramsey_replacement_six13_verify import incidence
from ramsey_replacement_six13_audit import audit


def main(cert):
    root=Path(__file__).parent; raw=cert.read_bytes()
    assert hashlib.sha256(raw).hexdigest()=='1dda3fe6a2bccecfb0144e4cad6fc89da8d82d8accaff801c6fd41e091714b68'
    assert struct.unpack_from('<III',raw)==(0x52424731,19,14000)
    smaller=audit(root/'ramsey_replacement_six13_smaller.txt');found=set()
    for line in (root/'ramsey_replacement_inside6_sources.txt').read_text().splitlines():
        a,b,e,d,p,*ns=map(int,line.split());assert len(ns)==len(set(ns))==13
        assert 0<e<1<<15 and 0<=d<64 and 0<=p<8192 and all(0<=w<64 for w in ns)
        g=incidence(6,[63^w for w in ns]);i=0
        for v in range(6):
            for u in range(v):
                if e>>i&1:g[v]|=1<<u;g[u]|=1<<v
                i+=1
        assert min(r.bit_count() for r in g)>=3 and len(set(g))==19
        for v,r in enumerate(g):
            assert not(r>>v&1)
            for u,s in enumerate(g):assert (r>>u&1)==(s>>v&1) and not(r>>u&1 and r&s)
        reached=1
        for _ in g:
            for v,r in enumerate(g):
                if reached>>v&1:reached|=r
        assert reached==(1<<19)-1
        ind=[0]
        for v,r in enumerate(g):ind.extend([s|1<<v for s in ind if not(r&s)])
        q=d|(p<<6);assert q in ind and max(map(int.bit_count,ind))==13
        assert (len(ind),sum(not(q&s) for s in ind))==(a,b)
        offset=12+8*(sum(1+x//64 for x in range(1,a))+b//64)
        assert struct.unpack_from('<Q',raw,offset)[0]>>(b%64)&1 and smaller[a,b]==18
        found.add((a,b))
    assert found=={(9014,8445)}
    print('Verified source: alpha=13, 19 vertices, internal edge, hard; pair (9014,8445); 18-vertex replacement.')


if __name__=='__main__':main(Path(sys.argv[1]))
