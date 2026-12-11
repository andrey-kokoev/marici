"""Build a positive order-16 certificate from the order-15 test and lifts.
Run with args run15 certificate_output coverage_holes_output [lift witness files].
The holes only guide positive witness search, not rejection of graph pairs.
"""
from collections import defaultdict
from pathlib import Path
import sys
r,cert,holes=map(Path,sys.argv[1:4]);m=defaultdict(set)
def add(a,b):
    if a<4096:m[a].add(b)
def old(a,b):
    add(a,b);add(2*a,b);add(2*a,2*b)
with (r/'cert').open() as f:
    for line in f:old(*map(int,line.split()))
for p in (r/f'e{i}' for i in [0,4,7,11]):
    with p.open() as f:
        next(f)
        for line in f:
            a,b,_=map(int,line.split());old(a,b)
for line in (r/'targets').read_text().splitlines():old(*map(int,line.split()))
for file in sys.argv[4:]:
    with open(file) as f:
        for line in f:
            a,b,*_=line.split();add(int(a),int(b))
with cert.open('w') as f:
    for a,bs in sorted(m.items()):
        for b in sorted(bs):print(a,b,file=f)
with holes.open('w') as f:
    for a in range(73,2001):
        for b in sorted(({a}|set(range(21,a-15)))-m[a]):print(a,b,file=f)
print('fully covered through',next((int(l.split()[0])-1 for l in holes.open()),2000))
