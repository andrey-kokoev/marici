"""Find seed-to-copy pairs that stay flippable in a family of cuts."""
from itertools import combinations,product
from functools import lru_cache
from check_free_cut_extensions import cases
from check_free_cut_templates import witness,valid
from check_axis_hinges_free_cut import geometry
from check_slant_hinges_free_cut import geom
from check_cut_germs import read

@lru_cache(None)
def free(row,n,i):
    if i is None or row[i]:return False
    w=witness(row,n,i)
    return w is not None and valid(w,row,n)


def family(hs, tag=None):
    from check_slant_hinges_free_cut import observations,QQ
    mid=observations(QQ.one,hs) if 1 in hs else read(0,hinges=hs)
    out=[]
    for label,(xs,t) in [('midpoint',mid),*cases(hs)]:
        if hs==(0,1,2) and label=='k**2 - 3':continue
        arm=xs[2][1]; p,g=geom(2-arm[0]) if 1 in hs else geometry(arm)
        assert list(p)==xs[:5]
        edges=list(combinations(range(len(xs)),2));row=tuple(t[e] for e in edges)
        idx={}
        for a,b,h in product(range(5),range(5),hs):
            x=xs.index(g(h,p[b]));e=tuple(sorted((a,x)))
            idx[a,b,h]=edges.index(e) if x>=5 else None
        item=(row,len(xs),idx)
        out.append(item if tag is None else (tag(p,g),item))
    return out


def audit():
    sets={hs:family(hs) for m in (1,2,3) for hs in combinations(range(4),m)}
    for hs,rows in sets.items():
        # Use the first admitted mirror. Both endpoints come from one seed site.
        h,a=next((h,a) for h,a in ((0,4),(3,1),(1,4),(2,1)) if h in hs)
        key=(a,a,h)
        assert all(free(r,n,idx[key]) for r,n,idx in rows),hs
        print(hs, 'mirror',h,'vertex',a,'cases',len(rows),flush=True)

if __name__=='__main__':audit()
