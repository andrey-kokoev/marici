"""Exact incidence overlay for all triangle-free labeled graphs through 9 labels.
uv run --with igraph python ramsey_incidence_neighbours.py
Each CSV record partitions one main-table cell by isolates and positive squares."""
from collections import Counter
from math import factorial
from pathlib import Path
import csv
import igraph as ig

def census(cap=9):
    level = {()}
    for n in range(cap+1):
        counts = Counter(); following = set()
        for edges in level:
            g = ig.Graph(n,edges); w = factorial(n)//g.count_automorphisms()
            adj = [sum(1<<j for j in g.neighbors(i)) for i in range(n)]
            ind = [0]
            for i,nb in enumerate(adj):
                ind += [s | (1<<i) for s in ind if s&nb == 0]
            square = any((adj[i]&adj[j]).bit_count()>=2 for i in range(n) for j in range(i))
            counts[max(s.bit_count() for s in ind),adj.count(0),int(square)] += w
            if n<cap:
                for s in ind:
                    h=g.copy();h.add_vertices(1);h.add_edges([(i,n) for i in range(n) if s>>i&1]);following.add(tuple(sorted(h.permute_vertices(h.canonical_permutation()).get_edgelist())))
        yield n,counts
        level=following

if __name__=='__main__':
    with Path(__file__).with_suffix('.csv').open('w',newline='') as f:
        out=csv.writer(f);out.writerow(['labels','largest_negative_set','isolated_labels','positive_square','labeled_count'])
        for n,c in census():
            for key,w in sorted(c.items()):out.writerow([n,*key,w])
            if n>=7:
                for a in (3,4,5):
                    t=[sum(w for (b,i,q),w in c.items() if a==b and q==s) for s in (0,1)]
                    z=[c[a,0,s] for s in (0,1)]
                    print(n,a,*t,*z)
