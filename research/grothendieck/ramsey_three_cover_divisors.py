"""Free/rooted gcd on the minimum-cover-three diagonal. Exact for n>=5.
Self-check against available direct orbit data and free/rooted divisibility."""
import csv
from math import comb, gcd
from pathlib import Path

# Forced labels, flexible labels, gcd for the graph on flexible labels.
TYPES = [(3,0,1),(2,2,1),(1,4,3),(0,5,12),(0,6,5)]

def arrow(n):
    if n==5:return 12,12  # five-cycle
    if n<5:raise ValueError('empty cell')
    free=rooted=0
    for c,s,b in TYPES:
        t=n-c-s
        w=comb(n,c)*comb(n-c,s)*b
        free=gcd(free,w)
        for z in (c,s,t):
            if z:
                assert w*z%n==0
                rooted=gcd(rooted,w*z//n)
    assert free%rooted==0 and n%(free//rooted)==0
    return free,rooted

if __name__=='__main__':
    with Path(__file__).with_name('ramsey_root_divisors.csv').open() as f:
        for row in csv.DictReader(f):
            n,a=int(row['n']),int(row['case'])
            if n>=5 and a==n-3: assert arrow(n)==(int(row['free']),int(row['rooted']))
    for n in range(5,21):print(n,n-3,*arrow(n))
