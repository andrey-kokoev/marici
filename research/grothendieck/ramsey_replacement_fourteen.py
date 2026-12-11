"""Compare all order-14 irreducible pairs with earlier pairs; verify certificates.
Usage: python ...py run13 run14 (see ramsey_replacement_bound.md).
"""
from pathlib import Path
import argparse


def collect(files):
    graphs=0; pairs=set()
    for path in files:
        with path.open() as f:
            z,w,num=map(int,next(f).split());assert z==w==0;graphs+=num
            for line in f:
                a,b,flag=map(int,line.split());assert 1<=b<=a and flag;pairs.add((a,b))
    return graphs,pairs


def witness(text,p):
    n=ord(text[0])-63;assert n==14
    g=[0]*n;pos=0
    for v in range(n):
        for u in range(v):
            if (ord(text[1+pos//6])-63)>>(5-pos%6)&1:
                g[v]|=1<<u;g[u]|=1<<v
            pos+=1
    assert any(r.bit_count()<=2 for r in g) or len(set(g))<n
    assert all(not(g[u]&g[v]) for u in range(n) for v in range(u) if g[u]>>v&1)
    ind=[s for s in range(1<<n) if not any(s>>v&1 and s&g[v] for v in range(n))];assert p in ind
    print('witness degree sequence:',sorted(r.bit_count() for r in g),'distinct neighborhoods:',len(set(g)))
    return len(ind),sum(not(s&p) for s in ind)


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('old',type=Path);p.add_argument('hard',type=Path);args=p.parse_args()
    nold,old=collect([args.old/'old',*(args.old/f's{i}' for i in range(32))]);n14,hard=collect(args.hard/f's{i}' for i in range(32))
    irr=sum(int((args.hard/f'c{i}').read_text().split()[-1]) for i in range(32))
    print('old graphs/pairs',nold,len(old),'connected min-degree-three graphs',n14,'irreducible graphs/pairs',irr,len(hard))
    residual=hard-old
    print('new pairs with an irreducible realization',sorted(residual))
    assert residual=={witness('M????B?gB_R_E{Zo?',2048),witness('M????B?gB_PovOFk?',2048)}=={(602,535),(606,539)}


if __name__=='__main__':main()
