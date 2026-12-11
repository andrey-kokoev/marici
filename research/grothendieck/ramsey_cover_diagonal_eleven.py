"""Verify diagonal support at k=11. Requires python-igraph (BLISS) and rustc.
Run with normal Python (assertions enabled). No graph catalogues as inputs.
"""
from math import factorial
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import igraph as ig
from ramsey_cover_union_mobius import shapes, independent_masks
from ramsey_native_finish import orbit_size
from ramsey_cover_support_prediction import counts_after_deletion


def extend(level):
    children = {}
    expected_weight = 0
    for adj, weight in level.items():
        n = len(adj)
        edges = [(v, u) for v in range(n) for u in range(v) if adj[v] >> u & 1]
        for d in independent_masks(adj):
            expected_weight += weight
            g = ig.Graph(n+1, edges + [(v,n) for v in range(n) if d >> v & 1])
            canon = g.permute_vertices(g.canonical_permutation())
            rows = tuple(sum(1 << u for u in ns) for ns in canon.get_adjlist())
            if rows not in children:
                w, r = divmod(factorial(n+1), canon.count_automorphisms())
                assert not r
                children[rows] = w
    assert sum(children.values()) == expected_weight
    return children


def kernel(exe, level, order=None):
    text = ''.join(' '.join(map(str,(w,*adj)))+'\n' for adj,w in level.items())
    args = [exe] if order is None else [exe,str(order)]
    lines = subprocess.check_output(args,input=text,text=True).splitlines()
    return {(k,a,b,e):c for k,a,b,e,c in (map(int,s.split()) for s in lines)}


def main():
    assert __debug__
    candidates = set()
    with TemporaryDirectory() as tmp:
        exe = Path(tmp)/('diag.exe' if os.name=='nt' else 'diag')
        subprocess.run(['rustc','-O','-C','overflow-checks=yes',Path(__file__).with_name('ramsey_cover_diagonal_kernel.rs'),'-o',exe],check=True)
        level = {():1}
        for n in range(11):
            for adj in level:
                i = counts_after_deletion(adj)
                candidates.add((i[0],0))
                candidates.update((i[0],i[p]) for p in independent_masks(adj))
            if n==9:
                # Old route: label the two extensions of a seven-vertex seed.
                old = kernel(exe,{g:orbit_size(g) for g in shapes(7)})
                assert kernel(exe,level,n)=={key:v for key,v in old.items() if key[0]==10}
                print('k=10: full signed coefficient regression passed',flush=True)
            if n==10:
                coeff = kernel(exe,level,n)
                support = {(a,b) for _,a,b,_ in coeff}
                print(f'k=11: {len(level)} shapes; {sum(level.values())} labeled nonroot graphs; '
                      f'{len(candidates)} candidates; {len(support)} survivors; {len(coeff)} nonzero degree coefficients')
                print('missing:',sorted(candidates-support),'unexpected:',sorted(support-candidates))
                assert support==candidates
            else:
                level = extend(level)


if __name__=='__main__':main()
