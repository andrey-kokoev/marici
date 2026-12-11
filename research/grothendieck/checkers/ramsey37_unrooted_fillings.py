"""Forget root and port marks; identify each filling in the 22-vertex catalogue. Requires igraph."""
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import igraph as ig
from ramsey37_core_only_fillings import recover


def decode(code):
    n=ord(code[0])-63
    bits=((ord(c)-63)>>k&1 for c in code[1:] for k in range(5,-1,-1))
    return ig.Graph(n,[(i,j) for j in range(n) for i in range(j) if next(bits)])


def key(g):
    h=g.permute_vertices(g.canonical_permutation())
    return tuple(sorted(tuple(sorted(e)) for e in h.get_edgelist()))

if __name__=='__main__':
    cat=Path(__file__).resolve().parents[2]/'chatgpt/ramsey/pauli-realization-catalogues'
    code=(cat/'r36_17.g6').read_text().splitlines()[4]; core=decode(code)
    rows,orbit=recover(code); records=defaultdict(list)
    for idx,c in enumerate((cat/'r37_22.g6').read_text().splitlines(),1):records[key(decode(c))].append(idx)
    groups=Counter()
    for r in sorted(rows):
        edges=core.get_edgelist()+[(21,17+i) for i in range(4)]+[(v,17+i) for i,s in enumerate(r) for v in range(17) if s>>v&1]
        g=ig.Graph(22,edges); matches=records[key(g)];assert len(matches)==1
        groups[matches[0]]+=1; print(r,'red edges',g.ecount(),'catalogue record',matches[0])
    print('unrooted record multiplicities',sorted(groups.items()))
