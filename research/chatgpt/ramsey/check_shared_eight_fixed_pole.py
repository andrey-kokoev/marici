"""Order 12: add one vertex fixed by the current quarter-turn. Preserve
both clique bounds and maximize legal one-row successors. At the pole,
test complete four-position orbits with distinct old contact sets."""
from check_shared_eight_orbit_write import (combinations,product,put,sizes,complete,step,
    initial_pair,two_arm_step,shared_square,spoke_layer,complementing_turn)


def homogeneous(g,q,b):
    return all((v in g[u])==b for u,v in combinations(q,2))


def legal_rows(g,bounds):
    V=set(range(len(g)))
    blocks=[[set(q) for q in combinations(V,k) if homogeneous(g,q,b)] for k,b in zip(bounds,(True,False))]
    for k in range(len(g)+1):
        for t in combinations(sorted(V),k):
            r=frozenset(t)
            if not any(q<=r for q in blocks[0]) and all(q&r for q in blocks[1]): yield r


def pole(g,orbits):
    bounds=sizes(g); choices=[]
    for bits in product((False,True),repeat=len(orbits)):
        r=set().union(*(set(o) for o,b in zip(orbits,bits) if b)); h=put(g,r)
        if sizes(h)==bounds: choices.append((r,list(legal_rows(h,bounds))))
    high=max(len(ls) for _,ls in choices)
    (r,rows),=[z for z in choices if len(z[1])==high]
    return put(g,r),rows,choices


def orbit_extensions(g,rows,rot,bounds):
    seen=set(); out=[]
    for r in rows:
        if r in seen: continue
        orbit=[]
        for _ in range(4):
            orbit.append(r);r=frozenset(rot[i] for i in r)
        seen.update(orbit)
        if len(set(orbit))!=4: continue
        for side,opp in product((False,True),repeat=2):
            h=g
            for i,q in enumerate(orbit):
                x=q|{len(g)+j for j in range(i) if (opp if i-j==2 else side)}
                if any(any(homogeneous(h,t,b) for t in combinations(w,k)) for w,k,b in
                       zip((x,set(range(len(h)))-x),bounds,(True,False))): break
                h=put(h,x)
            else: out.append((h,side,opp))
    return out


def audit():
    p,_=two_arm_step(initial_pair()); g,C,U=shared_square(p,(0,1)); orbits=(C,U,tuple(range(8,12)))
    rot={o[i]:o[(i+1)%4] for o in orbits for i in range(4)};rot[12]=12
    out=[]
    for r,gain in step(g,C,U,0):
        if sum(gain)!=1: continue
        h,_=complete(put(g,r),C,U); bounds=sizes(h); f,rows,table=pole(h,orbits)
        ex=orbit_extensions(f,rows,rot,bounds);out.append((f,ex))
        print('bounds',bounds,'pole contacts / next rows',[(sorted(q),len(ls)) for q,ls in table],
              'complete next orbits',len(ex))
        if len(table)>1:
            assert sorted(len(ls) for _,ls in table)==[0,7,17]
            assert all(not orbit_extensions(put(h,q),ls,rot,bounds) for q,ls in table if q!=f[-1])
    s=spoke_layer(g,C,U);d=complementing_turn(g,C,U)[0]
    assert out[0]==(s,[]) and len(out[1][1])==1
    h,side,opp=out[1][1][0];assert not side and opp
    # The choice of initial position for the final orbit does not change it.
    labels=list(range(8))+[8,10,12,14,16]; tail=[9,11,13,15]
    def matches(order):return all((j in h[i])==(order[j] in d[order[i]]) for i,j in combinations(range(17),2))
    assert any(matches(labels+tail[i:]+tail[:i]) for i in range(4))

if __name__=='__main__': audit()
