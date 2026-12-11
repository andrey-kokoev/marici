"""Extract first appearances of *odd parts* in the full cost-three catalogue rows.
Usage: python3 ... catalogue SMALL_DIR CACHE_DIR OUTPUT_DIR
       python3 ... audit CERTIFICATE [OUTPUT_DIR]
Output q<n> files are inputs for the C certificate finder; never use its early-stop
output as proof of catalogue coverage. See the accompanying note.
"""
from pathlib import Path
from collections import Counter
import sys

LOWER={1,3,5,7,9,11,13,15,17,19,21,23,25,27,33,37,41}


def catalogue(small,cache,out):
    out.mkdir(exist_ok=True);seen=set(); previous={}
    # Keep minimum orders of power-of-two first coordinates before each row.
    for n in range(1,14):
        by={}; paths=[small/f's{n}'] if n<=12 else [cache/f'run13/s{i}' for i in range(32)]
        for path in paths:
            with path.open() as f:
                assert next(f).startswith('0 0 ')
                for line in f:
                    a,b,flag=map(int,line.split())
                    assert 0<b<=a and flag in (2,4,6)
                    if a&(a-1)==0:by.setdefault(a,set()).add(b)
        if n>=4:
            a=1<<(n-3);bs=by.get(a,set())-previous.get(a,set());parts={b//(b&-b) for b in bs};new=parts-LOWER-seen
            (out/f'q{n}').write_text(''.join(f'{q}\n' for q in sorted(new)))
            print(n-3,len(bs),len(parts&LOWER),len(parts-LOWER),len(new),len(seen|new))
            seen.update(new)
        for a,v in by.items():previous.setdefault(a,set()).update(v)


def audit(cert,out=None):
    seen={};counts=Counter()
    for line in cert.read_text().splitlines():
        q,n,b,p,*g=map(int,line.split());full=(1<<n)-1
        assert q not in seen and q not in LOWER and q==b//(b&-b) and 0<=p<=full and len(g)==n
        for i,r in enumerate(g):
            assert 0<r<=full and not(r>>i&1) and not((p>>i&1) and r&p)
            for j,s in enumerate(g):
                assert (r>>j&1)==(s>>i&1) and not((r>>j&1) and r&s)
        ind=[0]
        for i,r in enumerate(g):ind.extend([z|1<<i for z in ind if not z&r])
        assert len(ind)==1<<(n-3) and sum(not(z&p) for z in ind)==b
        seen[q]=n;counts[n]+=1
    if out is not None:
        expected={int(q):n for n in range(4,14) for q in (out/f'q{n}').read_text().split()};assert seen==expected
    print('verified',len(seen),'distinct odd parts;',sorted(counts.items()))


if __name__=='__main__':
    mode,*args=sys.argv[1:];{'catalogue':catalogue,'audit':audit}[mode](*map(Path,args))
