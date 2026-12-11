"""Partition the second neighborhood of p at old vertex 5. Each side at
5 in that [4,4] graph, in its link color, is triangle-free with no
independent four. Canonicalize only its new names, separately on each side.
"""
from itertools import combinations
from check_entry_star_audit import base,stars
from check_companion_side_growth import constraints
from check_preparation_rigidity import certified_unsat
from check_finish_edge_bound import masks,rup
from check_rooted_side_templates import templates
from functools import lru_cache


@lru_cache(None)
def sides(o):return templates((0,)*o)


def split(h,p,G,seq,k,*,with_ids=False,open_cross=()):
    n=len(h);V=range(24);new=V[n:n+len(seq)]
    f={e:e[1] in h[e[0]] for e in combinations(range(n),2)}
    for i,j in open_cross:
        # Only release old links BETWEEN the two sides. The induced
        # stars and the rooted templates below are then unchanged.
        assert p not in (i,j) and ((i in h[p])!=(j in h[p]))
        del f[i,j]
    for j in V[n:]:f[p,j]=j in new
    for j in new:
        for i in G:
            if i<j:f[i,j]=i in G[j]
    return split_second_side(h,p,f,new,k,with_ids=with_ids)


def split_second_side(h,p,f,new,k,*,with_ids=False):
    n=len(h);V=range(24);miss=V[new.stop:]
    H=set(range(n))-h[p]-{p};a=5;pos=sorted(H&h[a]);neg=sorted(H-h[a]-{a});assert pos==[7,9,11] and neg==[8,12]
    for j in miss:f[a,j]=j<miss.start+k
    parts=[(True,pos,miss[:k]),(False,neg,miss[k:])]
    for color,R,T in parts:
        assert all(f[i,j]!=color for i,j in combinations(R,2))
        if len(T)>=len(sides(len(R))):return None
    ids={e:i+1 for i,e in enumerate(e for e in combinations(V,2) if e not in f)}
    cs=[[(1 if b else -1)*ids[e] for e,b in cl] for cl,_ in constraints(V,f)]
    aux=len(ids)
    for color,R,T in parts:
        group=R+list(T);cls=[]
        for graph in sides(len(R))[len(T)].values():
            aux+=1;cls.append(aux)
            for u,v in combinations(range(len(group)),2):
                if v<len(R):continue
                c=bool(graph[u]>>v&1)==color
                cs.append([-aux,(1 if c else -1)*ids[group[u],group[v]]])
        cs.append(cls)
    return (f,ids,cs) if with_ids else cs


def check_regular_witness():
    # Positive control for the normalization/encoding only. Not an input
    # to any of the negative certificates or to the boundary writer.
    from pysat.solvers import Solver
    from check_boundary_orientation import legal
    h,p=base();(G,seq),=[(G,s) for level in stars(h,p) for G,s in level if all(len(r)==4 for r in G.values())]
    for k in range(8):
        result=split(h,p,G,seq,k,with_ids=True)
        if result is None:continue
        f,ids,cs=result
        with Solver(name='cadical195',bootstrap_with=cs) as s:
            if not s.solve():continue
            model=set(s.get_model());m={**f,**{e:lit in model for e,lit in ids.items()}}
        legal(m,24);return k
    raise ValueError('regular control failed')


def star_key(h,G,seq,pm):
    n=len(h);rows=[tuple(sorted(pm[i] for i in r)) for r in seq]
    links=[tuple(sorted((rows[i],rows[j]))) for i,j in combinations(range(len(seq)),2) if n+j in G[n+i]]
    return tuple(sorted(rows)),tuple(sorted(links))


@lru_cache(None)
def analysis_cases():
    h,p=base();unit=dict(enumerate(range(len(h))));pi=unit.copy()
    for a,b in ((0,1),(3,4),(5,8),(6,10),(7,12),(9,11)):pi[a]=b;pi[b]=a
    assert all({pi[v] for v in r}==h[pi[i]] for i,r in enumerate(h))
    cases={};regular=[];levels=stars(h,p);assert [len(level) for level in levels]==[1,21,77,16]
    for level in levels:
        for G,seq in level:
            key=star_key(h,G,seq,unit)
            if all(len(r)==4 for r in G.values()):regular.append(seq);continue
            if key<=star_key(h,G,seq,pi):cases[key]=(G,seq)
    assert regular==[((0,4,10),(1,3,6))]
    return cases


def refute(key):
    h,p=base();G,seq=analysis_cases()[key];count=steps=0
    for k in range(24-len(h)-len(seq)+1):
        cs=split(h,p,G,seq,k)
        if cs is None:continue  # one side has no legal rooted graph
        count+=1
        if not rup([masks(c) for c in cs],0,0):steps+=certified_unsat(cs)
    return count,steps


def check(workers):
    from concurrent.futures import ProcessPoolExecutor
    print('Regular positive control, first-side additions at 5:',check_regular_witness(),flush=True)
    cases=analysis_cases();counts=steps=0
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for i,(n,s) in enumerate(pool.map(refute,cases),1):
            counts+=n;steps+=s
            if i%10==0:print('checked',i,'of',len(cases),flush=True)
    print('All nonregular entry neighborhoods excluded:',len(cases),'symmetry classes,',counts,'split formulas,',steps,'RUP additions (plus immediate conflicts).')

if __name__=='__main__':
    import sys
    check(int(sys.argv[1]) if len(sys.argv)>1 else 1)
