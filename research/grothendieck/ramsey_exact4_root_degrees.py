"""Seven labels, Exactly 4. Count completions of one fixed neighborhood per degree."""
from itertools import combinations
from math import comb
from pathlib import Path
import csv
pairs=list(combinations(range(6),2));ways=[0]*5
for mask in range(1<<15):
    adj=[0]*6
    for b,(i,j) in enumerate(pairs):
        if mask>>b&1: adj[i]|=1<<j;adj[j]|=1<<i
    if any(adj[i]>>j&1 and adj[i]&adj[j] for i,j in pairs):continue
    ind=[0]
    for i in range(6):ind += [s|(1<<i) for s in ind if not s&adj[i]]
    a=max(s.bit_count() for s in ind)
    for d in range(5):
        A=(1<<d)-1
        if A in ind and max(a,1+max(t.bit_count() for t in ind if not t&A))==4:ways[d]+=1
rows=[(d,comb(6,d),v,comb(6,d)*v) for d,v in enumerate(ways)]
assert sum(r[-1] for r in rows)==100107 and ways[4]==50+221
with Path(__file__).with_suffix('.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['degree','starts','ways','count']);w.writerows(rows)
print(rows)
