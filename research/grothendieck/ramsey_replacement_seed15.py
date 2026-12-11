"""Positive certificates for the order-15 test. Inputs are complete run13 and
optional order-15 sample shards (only their reducible witness flag is used).
"""
from pathlib import Path
from collections import defaultdict
import sys
r=Path(sys.argv[1]);old=defaultdict(set)
for path in [r/'old',*(r/f's{i}' for i in range(32))]:
    with path.open() as f:
        next(f)
        for l in f:
            a,b,_=map(int,l.split());old[a].add(b)
assert sum(map(len,old.values()))==651701
m=defaultdict(set)
for a,bs in old.items():
    for c,d in [(1,1),(2,1),(2,2),(3,2),(3,3),(4,1),(4,2),(4,4)]:
        if a*c<4096:m[a*c].update(b*d for b in bs)
for path in map(Path,sys.argv[2:]):
    with path.open() as f:
        next(f)
        for l in f:
            a,b,flag=map(int,l.split())
            if flag&2 and a<4096:m[a].add(b)
for a,bs in sorted(m.items()):
    for b in sorted(bs):print(a,b)
