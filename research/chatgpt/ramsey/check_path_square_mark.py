"""Independent audit of the *unfixed* primary row. The marked seed head
and the two ends of the seed path (delete its far corner), entry vertex,
and growing-class exterior square are hypotheses. No other old contacts
of the proposed primary are inputs. This is not a stopping rule.
"""
from functools import lru_cache
from itertools import combinations
from check_two_exterior_squares import exterior
from test_seed_finish import before_preparation,forward_stages
from check_boundary_orientation import matrix,legal
from check_split_entry_misses import split_second_side
from check_entry_star_audit import base,stars
from check_companion_side_growth import constraints,reduce_units
from check_preparation_rigidity import lex_rows,certified_unsat
from check_finish_edge_bound import masks,rup


def mark(h,p,frame,seed,edge,first):
    H,Q=exterior(h,p,first);tail,head=edge
    mid,=h[tail]&seed&frame.corners;far,=(seed&frame.corners)-{tail,mid}
    path=seed-{far};ends={v for v in path if len(h[v]&path)==1};assert len(ends)==2
    pins={i:first for i in Q|{p}};pins.update({v:True for v in ends});pins[head]=not first
    return pins,ends,far


def diagonal():
    from pysat.solvers import Solver
    # The marked primary is not compulsory even at order 24. Check a
    # positive witness on the unreflected order-18 prefix, without search.
    alternative=[(6,8,12,14,17),(2,3,4,6,10,13,18),(0,4,5,8,10,16,17,18,19),
                 (0,4,5,6,7,12,15,18,20),(0,2,5,9,11,13,17,19,20),(0,1,3,4,9,14,18,19,21,22)]
    _,_,g=forward_stages(3,4,2);edge=(0,1)
    for seed in (set(range(5)),{0,1,2,4,6}):
        h,p,first,fr=before_preparation(g,seed,edge,(4,4));y=p+1;V=range(24)
        pins,ends,far=mark(h,p,fr,seed,edge,first);Y=seed-{far};assert h[y]&set(range(y))==Y
        f={e:e[1] in h[e[0]] for e in combinations(range(y),2)}
        if seed==set(range(5)):
            alt=f.copy()
            for j,r in enumerate(alternative,y):
                alt.update({(i,j):i in r for i in range(j)})
                assert set(r)&set(range(y))!=Y
            legal(alt,24)
        ids={e:i+1 for i,e in enumerate(e for e in combinations(V,2) if e not in f)}
        cs=[[(1 if b else -1)*ids[e] for e,b in cl] for cl,_ in constraints(V,f)]
        # Name the proposed primary first; only the other new labels are interchangeable.
        lex_rows(cs,ids,y+1,24,len(ids));cs.append([(-1 if i in Y else 1)*ids[i,y] for i in range(y)])
        units={v:(1 if b else -1)*ids[v,y] for v,b in pins.items()}
        proof=certified_unsat(cs+[[u] for u in units.values()]);print('Diagonal',seed,'steps',proof)
        # All three seed marks matter with just the exterior flag fixed.
        with Solver(name='cadical195',bootstrap_with=cs) as sl:
            for omit in ends|{edge[1]}:
                assert sl.solve(assumptions=[u for v,u in units.items() if v!=omit])
                model=set(sl.get_model());m={**f,**{e:j in model for e,j in ids.items()}};legal(m,24)


@lru_cache(None)
def tri_patterns(extra):
    h,p=base();y=p+1
    # p and the seed-path ends force misses at 0,1,2 by first fours.
    # The untouched H links 7 and 12 are released below. In N(p), 6
    # is missed WLOG. The involution of the order-14 graph swaps 6,10
    # and the path ends; it reverses the seed edge, but BOTH ends of
    # that edge are already forced misses. It preserves the square.
    pi=dict(enumerate(range(y)))
    for a,b in ((0,1),(3,4),(5,8),(6,10),(7,12),(9,11)):pi[a],pi[b]=b,a
    assert all({pi[j] for j in h[i] if j<y}==h[pi[i]]&set(range(y)) for i in range(y))
    assert {pi[i] for i in (3,4,5,8,9,11,p)}=={3,4,5,8,9,11,p}
    assert all(any(b in h[a] for a,b in combinations(h[v]&{3,4,p},2)) for v in (0,1,2))
    for i in ((6,) if extra else (6,10)):
        h[i].remove(y);h[y].remove(i)
    levels=stars(h,p,distinct=False)
    return h,p,[[(G,s) for G,s in level] for level in levels]


def triangle_formula(extra,j,k,patterns):
    h,p,L=tri_patterns(extra);n=len(h);V=range(24);new=V[n:n+j]
    f=matrix(h);del f[7,14],f[12,14];f.update({(p,i):i in new for i in V[n:]})
    # Merge the common bits of this group of possible first neighborhoods.
    bits=[{(a,b):a in G[b] for b in new for a in G if a<b} for G,s in patterns]
    varying=[]
    for e in bits[0]:
        if all(b[e]==bits[0][e] for b in bits):f[e]=bits[0][e]
        else:varying.append(e)
    res=split_second_side(h,p,f,new,k,with_ids=True)
    if res is None:return None
    _,ids,cs=res
    if varying:
        aux=max(abs(x) for cl in cs for x in cl);opts=[]
        for b in bits:
            aux+=1;opts.append(aux)
            for e in varying:cs.append([-aux,(1 if b[e] else -1)*ids[e]])
        cs.append(opts)
        # Channel back for propagation: whichever permitted template is
        # selected must support the chosen sign on each variable.
        for e in varying:
            for c in (False,True):cs.append([(-1 if c else 1)*ids[e]]+[o for o,b in zip(opts,bits) if b[e]==c])
    return cs


@lru_cache(None)
def groups(extra,j):
    h,p,L=tri_patterns(extra);level=L[j]
    if not extra:
        from check_split_entry_misses import star_key
        pi=dict(enumerate(range(len(h))));ident=pi.copy()
        for a,b in ((0,1),(3,4),(5,8),(6,10),(7,12),(9,11)):pi[a],pi[b]=b,a
        # Keep ties (including repeated traces). Only discard a strict
        # loser; its reflected naming occurs somewhere in the same level.
        level=[(G,s) for G,s in level if star_key(h,G,s,ident)<=star_key(h,G,s,pi)]
    width={0:1,1:4,2:18,3:64}.get(j,1000)
    return [level[i:i+width] for i in range(0,len(level),width)]


def jobs():
    for extra in (False,True):
        h,p,L=tri_patterns(extra)
        for j in range(len(L)):
            for k in range(10-j):
                if k>5 or 9-j-k>6:continue
                for batch in range(len(groups(extra,j))):yield extra,j,k,batch


def refute(job):
    extra,j,k,b=job;cs=triangle_formula(extra,j,k,groups(extra,j)[b]);assert cs is not None
    return 0 if rup([masks(c) for c in cs],0,0) else certified_unsat(cs)


def check_previous_cut():
    # Compare the new seed-path writer with the previous exterior-cut policy.
    # This comparison supplies no input to either selector.
    _,_,g=forward_stages(3,4,2);edge=(0,1)
    for seed in (set(range(5)),{0,1,2,4,6}):
        for src in ((3,5),(4,4)):
            h,p,b,fr=before_preparation(g,seed,edge,src);n=p+1
            mid,=g[0]&seed&fr.corners;far,=(seed&fr.corners)-{0,mid}
            f={e:e[1] in h[e[0]] for e in combinations(range(n),2)}
            f.update({**{(i,n):b for i in set(range(n))-seed},(far,n):False})
            z,_=reduce_units(constraints(range(n+1),f),{});assert z is not None
            row={i for i in range(n) if f.get((i,n),z.get((i,n),True))}
            assert row==h[n]&set(range(n))


def check(workers):
    from concurrent.futures import ProcessPoolExecutor
    check_previous_cut();diagonal();jj=list(jobs());steps=0
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for i,s in enumerate(pool.map(refute,jj),1):
            steps+=s
            if i%25==0:print('checked',i,'of',len(jj),flush=True)
    print('Triangle: seed-path ends and exterior flag force both additional corner-trace contacts;',len(jj),'formulas;',steps,'RUP additions plus immediate conflicts.')

if __name__=='__main__':
    import sys
    check(int(sys.argv[1]) if len(sys.argv)>1 else 1)
