"""Enumerate every (3,4) survivor and its Exactly 3 gain. Group the gain by
x -> ax+b mod n with a^3=1 mod n. No third-party dependencies.
"""
import csv
from collections import Counter
from itertools import combinations
from math import gcd
from pathlib import Path

def run():
    level={0:[0]};rows=[]
    for n in range(1,10):
        pairs=sorted(combinations(range(n),2),key=lambda p:p[1]); bit={p:1<<i for i,p in enumerate(pairs)}
        nex={};gain=set();diag=0
        for m,ind in level.items():
            for s in ind:
                ext=[t | 1<<(n-1) for t in ind if not t&s]
                if any(x.bit_count()>3 for x in ext):continue
                v=m|sum(bit[i,n-1] for i in range(n-1) if s>>i&1); nex[v]=ind+ext
                if any(x.bit_count()==3 for x in nex[v]):
                    gain.add(v);diag+=not any(x.bit_count()==3 for x in ind)
        level=nex
        per=[[(a*i+b)%n for i in range(n)] for a in range(n) if gcd(a,n)==1 and (a**3-1)%n==0 for b in range(n)]
        maps=[[bit[tuple(sorted((p[i],p[j])))] for i,j in pairs] for p in per]
        left=gain.copy();hist=Counter()
        while left:
            v=next(iter(left));ix=[i for i in range(len(pairs)) if v>>i&1];o={sum(p[i] for i in ix) for p in maps};assert o<=left;left-=o;hist[len(o)]+=1
        assert sum(s*c for s,c in hist.items())==len(gain)
        rows.append((n,len(level),len(gain),diag,len(gain)-diag,len(maps),';'.join(f'{s}:{c}' for s,c in sorted(hist.items()))));print(rows[-1])
    assert not level
    return rows

if __name__=='__main__':
    with Path(__file__).with_suffix('.csv').open('w',newline='') as f:
        out=csv.writer(f);out.writerow('labels cumulative gain diagonal vertical group_size orbit_histogram'.split());out.writerows(run())
