"""Erase increases and append them on the right. Test separation with the
prefix-permutation Gram form, using no destination history basis.
"""
from collections import Counter
from functools import lru_cache
from itertools import permutations
from pathlib import Path
import json
from ramsey_reachable_word_basis import order_counts_cached,aut,candidates
from ramsey_closed_graded_layer import exhaustive,edges


@lru_cache(None)
def theta(word):
    positions=[i for i,c in enumerate(word) if c=='I'];out=Counter()
    for selector in range(1<<len(positions)):
        drop={j for i,j in enumerate(positions) if selector>>i&1};k=len(drop)
        out[''.join(c for i,c in enumerate(word) if i not in drop)+'I'*k]+=(-1)**k
    return {w:n for w,n in out.items() if n}


def gram(gs,tests):
    # H(u,v) = sum over permutations of the joint two-chain count. For the
    # larger slice group the same count by shape: f_u(G)f_v(G)/|Aut(G)|.
    h=[[0]*len(tests) for _ in tests]
    for g in gs:
        f=order_counts_cached(g);w=aut(g);z=[sum(n*f.get(u,0) for u,n in t.items()) for t in tests];assert all(x%w==0 for x in z)
        for i,x in enumerate(z):
            for j,y in enumerate(z):h[i][j]+=(x//w)*y
    return h


def determinant(a,p):
    a=[[x%p for x in row] for row in a];d=1
    for i in range(len(a)):
        j=next((j for j in range(i,len(a)) if a[j][i]),None)
        if j is None:return 0
        if i!=j:a[i],a[j]=a[j],a[i];d=-d
        v=a[i][i];d=d*v%p
        for j in range(i+1,len(a)):
            q=a[j][i]*pow(v,-1,p)%p
            for k in range(i,len(a)):a[j][k]=(a[j][k]-q*a[i][k])%p
    return d%p


def check_small():
    perms=list(permutations(range(4)));graphs=exhaustive(4);known=Counter();words=candidates(4,2)
    for g,d in graphs.items():
        if d!=2:continue
        def history(p):
            old=0;w=''
            for j in range(1,5):
                v=p[:j];a=max(k.bit_count() for k in range(1<<j) if not edges(v[i] for i in range(j) if k>>i&1)&g);w+='I' if a>old else 'S';old=a
            return w
        u=history(perms[0]);known.update((u,history(p)) for p in perms)
    from ramsey_reachable_word_basis import code
    gs={code(tuple(sum(1<<j for j in range(4) if j!=i and g&edges([i,j])) for i in range(4))) for g in graphs if graphs[g]==2}
    t=[theta(u) for u in words];assert gram(gs,t)==[[sum(n*m*known[u,v] for u,n in x.items() for v,m in y.items()) for y in t] for x in t]


def main():
    check_small();root=Path(__file__).parent;data=json.loads((root/'ramsey_shape_layer_8_9.json').read_text());basis=json.loads((root/'ramsey_reachable_basis_8_9.json').read_text())['8,4']['basis'];p=1009
    gs=[tuple(g) for g,a in zip(data['child_adjacency'],data['child_grade']) if a==4]
    assert all(not theta(w) for w in candidates(9,4) if w.endswith('I'))
    H=gram(gs,[theta(u+'S') for u in basis]);d=determinant(H,p);assert d
    print('source words / projected two-chain Gram determinant modulo',p,len(basis),d)

if __name__=='__main__':main()
