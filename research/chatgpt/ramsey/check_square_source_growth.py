"""Experimental continuations from the canonical shared square eight.
Inputs are an oriented edge in the built pentagon and the next target. No
cyclic source matrix, embedding, extension size or comparison is an input.
"""
from itertools import combinations
from check_companion_side_growth import reduce_units
from check_flag_square_entry import extend_source
from ramsey_forward_constructor import shared_square
from ramsey_batch_links import wire_footprints


def checked_extension(old, rows, target):
    n=len(rows); V=set(range(n))
    assert all(i not in r and r<=V and all(i in rows[j] for j in r) for i,r in enumerate(rows))
    assert all(rows[i]&set(range(len(old)))==r for i,r in enumerate(old))
    for size,color in zip(target,(True,False)):
        assert all(any((j in rows[i])!=color for i,j in combinations(q,2)) for q in combinations(range(n),size))
    return rows


def spoke_layer(g,C,U):
    # One new spoke per corner, and a common center for the new spokes.
    # The pole and corners now have degree four. To match that degree,
    # each new arm needs two old spokes. It cannot meet its own spoke
    # (triangle) or an opposite pair (triangle). Thus it needs the spoke
    # opposite its own, plus one adjacent spoke. Use the predecessor in
    # the directed frame on every arm. Do not try both orientations.
    contacts=[{c,U[(i+2)%4],U[(i-1)%4]} for i,c in enumerate(C)] + [set()]
    h,_=wire_footprints(g,contacts,(3,5))
    return checked_extension(g,h,(3,5))


def complementing_turn(g,C,U):
    # For the diagonal target make one step exchange the two classes.
    # An even number of steps advances one corner. Two cannot work: a
    # corner has one first and three second links to the old spokes, but
    # a spoke does not have three first links to the old corners. Use the
    # next even subdivision, four: insert two positions after each old
    # corner-spoke pair. Fix a pole and alternate its incident links.
    n=len(g); ring=[]
    for i,(c,u) in enumerate(zip(C,U)):
        ring.extend((c,u,n+2*i,n+2*i+1))
    L=len(ring); pole=L; V=range(L+1); pos={v:k for k,v in enumerate(ring)}
    def chord(i,j):
        if j==pole: return 0,bool(pos[i]%2)
        a,b=sorted((pos[i],pos[j])); d=b-a
        # Start from the other end if that gives the shorter chord.
        if 2*d>L: d=L-d;a=b
        return d,bool(a%2)
    es={e:chord(*e) for e in combinations(V,2)}
    base={0:False}  # pole misses corners, meets their images under the turn
    for e in combinations(range(n),2):
        d,flip=es[e]; value=(e[1] in g[e[0]])^flip
        assert base.setdefault(d,value)==value
    # Every monochrome-four prohibition is a clause on signed chord types.
    # Repeated literals denote one link type; opposite literals make the
    # clause automatic. Only unit deductions, never trials of chord values.
    cs=[]
    for q in combinations(V,4):
        # Derive the old contacts without using ANY new--new chord.
        if sum(i>=n for i in q)>1:continue
        for c in (False,True):
            clause={(d,(not c)^flip) for e in combinations(q,2) for d,flip in [es[e]]}
            if not any((d,not val) in clause for d,val in clause): cs.append((list(clause),q))
    z,proof=reduce_units(cs,base)
    assert z is not None and all(d in z for d,_ in es.values())
    contacts=[{i for i in range(n) if z[es[i,j][0]]^es[i,j][1]} for j in V[n:]]
    h,_=wire_footprints(g,contacts,(4,4))
    assert all((j in h[i])==(z[d]^flip) for (i,j),(d,flip) in es.items())
    return checked_extension(g,h,(4,4)),proof


def run(pentagon,edge,via):
    g,C,U=shared_square(pentagon,edge)
    if via==(3,5): source=spoke_layer(g,C,U)
    elif via==(4,4): source,_=complementing_turn(g,C,U)
    else: raise ValueError('unimplemented square route')
    return extend_source(source,set(range(len(pentagon))),set(range(len(g))),via)


if __name__=='__main__':
    from ramsey_forward_constructor import initial_pair,two_arm_step
    pentagon,_=two_arm_step(initial_pair())
    for via in ((3,5),(4,4)):
        _,matrix,_=run(pentagon,(0,1),via)
        print('via',via,'checked final order',1+max(j for _,j in matrix))
