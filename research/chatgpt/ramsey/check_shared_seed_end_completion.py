"""Complete the rare-end move, using the old eight and the two entry rows.
No reference row in selection. Distinguish the marks on the old source
from contacts to the two later vertices. Test the endpoint-only read too."""
from check_shared_seed_path_end import (candidates,put,sizes,choose,exhausted_entry,pole,
    orbit_extensions,complete,step,initial_pair,two_arm_step,shared_square)
from random import Random


def select(g,source,eight,seed,corners,entry,last,D):
    assert set(range(len(g)))-source=={entry,last}
    # Read the omitted seed vertex at the old ends of the last write.
    omit,=[v for v in seed if (last in g[v])==D]
    _,end,pools=candidates(g,seed,omit,D)
    rest=eight-seed
    need=(corners if D else eight-corners)&rest
    frame=[r for r in pools[end] if r&rest==need]
    common={v for v in source-eight if (entry in g[v])==(last in g[v])}
    pool=[r for r in frame if r&common==g[last]&common]
    high=max(len(r&source) for r in pool)
    top=[r for r in pool if len(r&source)==high]
    low=min(len(r-source) for r in top)
    win,=[r for r in top if len(r-source)==low]
    stats=len(pools[end]),len(frame),len(pool),len(top)
    return win,omit,end,stats


def audit():
    from check_spoke_far_end_write import local
    from check_pivot_preparation import prepare
    p,_=two_arm_step(initial_pair());g,C,U=shared_square(p,(0,1));seed=set(range(5));A=set(range(8))
    O=(C,U,tuple(range(8,12)));rot={o[i]:o[(i+1)%4] for o in O for i in range(4)};rot[12]=12
    for first,gain in step(g,C,U,0):
        if sum(gain)!=1:continue
        h,_=complete(put(g,first),C,U);bounds=sizes(h);f,rs,_=pole(h,O)
        ex=orbit_extensions(f,rs,rot,bounds)
        if ex:(f,_,_),=ex
        (D,r,_,_,_),_=exhausted_entry(f,seed,A);entry=len(f);S=set(range(entry));h=put(f,r)
        r,_,_,_=choose(h,seed,C[0],D);last=len(h);h=put(h,r)
        q,v,e,stats=select(h,S,A,seed,set(C),entry,last,D)
        assert sizes(put(h,q))==(3,4)
        assert q==(local(h,S,A)[1] if D else prepare(h)[1])
        assert stats==((343,40,28,1) if D else (503,28,14,2))
        # An edge-end lookup alone cannot predict the outside signs.
        sig=lambda w:(v in h[w],e in h[w])
        assert any(sig(x)==sig(y) for x in q-seed for y in S-seed-q)
        perm=list(range(len(h)));Random(1519).shuffle(perm);pi=lambda x:{perm[i] for i in x}
        m=[set() for _ in h]
        for i,w in enumerate(h):m[perm[i]]=pi(w)
        assert select(m,pi(S),pi(A),pi(seed),pi(set(C)),perm[entry],perm[last],D)==(pi(q),perm[v],perm[e],stats)
        print(len(h),'edge',(v,e),'pool counts',stats,'row',sorted(q))

if __name__=='__main__':audit()
