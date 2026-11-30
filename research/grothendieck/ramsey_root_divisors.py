"""Enumerate gain cells through 9 labels and compare orbit gcds with one root fixed.
Run: uv run --with igraph python ramsey_root_divisors.py"""
import csv
from math import factorial,gcd
from pathlib import Path
import igraph as ig

def census(cap):
    level={()}
    for n in range(cap+1):
        cells={}; following=set()
        for edges in level:
            g=ig.Graph(n,edges); ind=[0]
            for i in range(n):
                nb=sum(1<<j for j in g.neighbors(i)); ind += [s|1<<i for s in ind if not s&nb]
            a=max(2,max(s.bit_count() for s in ind)) # table groups alpha <= 2
            if n and a<=6:
                total,u,r=cells.get(a,(0,0,0)); w=factorial(n)//g.count_automorphisms()
                for i in range(n):
                    h=g.count_automorphisms(color=[int(j==i) for j in range(n)])
                    r=gcd(r,factorial(n-1)//h)
                cells[a]=(total+w,gcd(u,w),r)
            if n<cap and a<=6:
                for s in ind:
                    h=g.copy(); h.add_vertices(1); h.add_edges([(i,n) for i in range(n) if s>>i&1]); following.add(tuple(sorted(h.permute_vertices(h.canonical_permutation()).get_edgelist())))
        for a,(total,u,r) in sorted(cells.items()):
            assert u%r==0 and n%(u//r)==0 and total%u==0
            yield n,a,total,u,r,total//r
        level=following

if __name__=='__main__':
    with Path(__file__).with_suffix('.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow('n case count free rooted residual'.split());w.writerows(census(9))
