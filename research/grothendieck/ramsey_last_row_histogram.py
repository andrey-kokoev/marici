"""Exact labeled extension histogram one level before the largest graphs.
Deleting each vertex in each complete terminal-catalogue record supplies its
parent class H. A deletion contributes |Aut(H)|/|Aut(G)| rows per named H
when contributions with isomorphic parents are counted together."""
from collections import defaultdict,Counter
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import igraph as ig
D=Path(__file__).resolve().parents[1]/'chatgpt/ramsey/pauli-realization-catalogues'
def run(k,n,total):
 rows=defaultdict(Q);aut={};check=0
 for line in (D/f'r3{k}_{n}.g6').read_text().splitlines():
    b=''.join(f'{ord(c)-63:06b}' for c in line[1:]);g=ig.Graph(n,[(i,j) for j in range(n) for i in range(j) if b[j*(j-1)//2+i]=='1']);a=g.count_automorphisms();check+=factorial(n)//a
    for i in range(n):
        h=g.copy();h.delete_vertices(i);s=tuple(sorted(h.permute_vertices(h.canonical_permutation()).get_edgelist()));rows[s]+=Q(1,a)
        if s not in aut:aut[s]=h.count_automorphisms()
 hist=Counter()
 for s,w in rows.items():
    d=w*aut[s];assert d.denominator==1;hist[int(d)]+=factorial(n-1)//aut[s]
 hist[0]=total-sum(hist.values());assert hist[0]>=0 and sum(h*v for h,v in hist.items())==check;print(k,n-1,dict(sorted(hist.items())),flush=True)
if __name__=='__main__':run(6,17,47275926432134400);run(7,22,56848389629244457660416000)
