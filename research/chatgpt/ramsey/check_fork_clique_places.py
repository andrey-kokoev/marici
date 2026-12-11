"""Single-place theorem at the entrance to [4,5]. No extension search.
For the unchanged class U, each old U-clique of size u-2 has places for
at most d common U contacts after D increases from d to d+1. In each of
our regular sources exactly d-1 of those places are already occupied.
"""
from itertools import combinations


def is_clique(g,vertices,first):
    return all((j in g[i])==first for i,j in combinations(vertices,2))


def remaining_places(g,source,target):
    delta=tuple(b-a for a,b in zip(source,target))
    if len(delta)!=2 or delta not in ((1,0),(0,1)): raise ValueError('need one unit increase')
    d_index=delta.index(1);u_index=1-d_index
    first=u_index==0; d=source[d_index]; u=source[u_index]; V=set(range(len(g)))
    U=g if first else [V-{i}-r for i,r in enumerate(g)]
    places={}
    for q in combinations(sorted(V),u-2):
        if not is_clique(g,q,first):continue
        common=set.intersection(*(U[i] for i in q))
        assert len(common)==d-1 and is_clique(g,common,not first)
        places[frozenset(q)]=common
    return first,places


def claimed(first,places,V,first_contacts):
    S=first_contacts if first else V-first_contacts
    return {q for q in places if q<=S}


def check_packing(g,source,final):
    n=len(g); V=set(range(n));first,places=remaining_places(g,source,(4,5))
    used=set(); sizes=[]
    for j in range(n,1+max(v for _,v in final)):
        R={i for i in V if final[i,j]}; new=claimed(first,places,V,R)
        assert used.isdisjoint(new);used.update(new);sizes.append(len(new))
    return len(places),len(used),sizes


def fork_obstruction(g,arm_frame,diagonal_frame):
    """No joint [4,5] host fixing this eight, even without the triangle pole.
    The indices below denote old corners, old spokes, and their forced roles,
    NOT proposed links between branches. No such link is assigned or tested.
    """
    from check_square_incidence_lift import lift
    C=arm_frame.corners; U=arm_frame.spokes; n=len(g)
    assert C==diagonal_frame.corners and U==diagonal_frame.spokes
    t,_=lift(g,arm_frame,(3,5)); h,_=lift(g,diagonal_frame,(4,4))
    arms=dict(zip(sorted(C),range(n+1,len(t))))
    pole=n; assert h[pole]&set(range(n))==U
    # Triangle arms have 3 old contacts; all new diagonal roles have 4 or
    # 5. Thus an arm cannot secretly name an existing diagonal vertex.
    old=set(range(n))
    assert all(len(t[v]&old)==3 for v in arms.values())
    assert all(len(r&old) in (4,5) for r in h[n:])
    pairs=[(a,b) for a,b in combinations(C,2) if b not in g[a]]
    assert len(pairs)==2 and set(pairs[0]).isdisjoint(pairs[1])
    for pair in pairs:
        # The opposite two corners and these two arms form a blue four.
        # The diagonal pole misses both corners and must meet an arm here.
        W=(C-set(pair))|{arms[i] for i in pair}
        assert len(W)==4 and is_clique(t,W,False) and not h[pole]&(C-set(pair))
    first,places=remaining_places(h,(4,4),(4,5));assert first
    for a in pairs[0]:
        for b in pairs[1]:
            u,=(t[arms[a]]&t[arms[b]]&U)
            # These two required meets would consume the same last place.
            assert frozenset((pole,u)) in places


def keep_seed_path(g,frame,seed):
    """Attainment on matched frames: keep the triangle pole and its three
    seed-corner arms. This is a partial amalgam, not a new run to order 24.
    """
    from check_square_incidence_lift import lift
    from check_companion_side_growth import constraints,implications
    from ramsey_batch_links import wire_footprints
    diagonal,_=lift(g,frame,(4,4))
    n=len(diagonal); old=set(range(len(g))); pole=len(g)
    path=frame.corners&seed; V=range(n+len(path)); news=V[n:]
    assert sorted(len(g[c]&path) for c in path)==[1,1,2]
    f={e:e[1] in diagonal[e[0]] for e in combinations(range(n),2)}
    for c,x in zip(sorted(path),news):
        footprint={c}|frame.band[c]
        f.update({(i,x):i in footprint for i in old})
        # Cover the path ends at the diagonal pole. Their spoke pairs are
        # disjoint. Meeting the middle there would reuse a saturated edge.
        f[pole,x]=(len(g[c]&path)==1)
    f.update({e:False for e in combinations(news,2)})  # preserve the triangle arms
    edges=[e for e in combinations(V,2) if e not in f]
    z=implications(constraints(V,f),edges,{})
    assert z is not None
    # Explicit assignment on the remaining cross links, not an implication:
    # take the class opposite to that old vertex's link to the diagonal pole.
    h={**f,**{e:z.get(e,e[0] not in diagonal[pole]) for e in edges}}
    assert not constraints(V,h)
    rows=[{j for j in V if j!=i and h[tuple(sorted((i,j)))]} for i in V]
    # Put the triangle pole back. It misses the whole diagonal source,
    # which has no blue four, and meets only the mutually missing arms.
    out,_=wire_footprints(rows,[set(news)],(4,5))
    return out,len(z),len(edges)-len(z)


if __name__=='__main__':
    from ramsey_forward_constructor import forward_stages
    from check_square_incidence_lift import select_band,lift
    from check_flag_square_entry import extend_source
    _,five,g=forward_stages(3,4,2); S=set(range(len(five)));V=set(range(len(g)))
    frame=select_band(g,(0,1),S)
    for target in ((3,5),(4,4)):
        src,_=lift(g,frame,target);_,final,_=extend_source(src,S,V,target)
        print(target,'places, used, claims per new row:',check_packing(src,target,final))
    fork_obstruction(g,frame,frame)
    print('Opposite arm pairs force two claims at one pole edge: joint host excluded.')
    h,forced,assigned=keep_seed_path(g,frame,S)
    print('Partial joint host:',len(h),'cross links deduced/defaulted:',forced,assigned)
