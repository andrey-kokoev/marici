"""Grow a batch from the checked 26. For each new row keep the union of
prior old contacts and take a minimum hitting set of its remaining forbidden
subsets. No tie-break: report all minima. Verify each finished graph."""
from check_55_cover_tag_handoff import parent,select,write_chart,handoff,K

def run(via,verbose=True):
    src=parent(via);c=select(src);_,m,_=write_chart(src,c);h,_,_=handoff(m,c);V=set(range(24))
    for b in (2,3):
        U=set.union(*(r&V for r in h[24:]));W=V-U;assert len(h)==24+b
        needs=[s for s in K(sorted(W),4-b) if all(j not in h[i] for i,j in K(s,2))];best=[]
        for k in range(len(W)+1):
            best=[s for s in K(sorted(W),k) if all(set(s)&set(q) for q in needs)]
            if best:break
        if verbose:print(via,'batch so far',b,'misses',sorted(W),'obligations',needs,'minimum repairs',best)
        assert len(best)==1
        r=U|set(best[0]);v=len(h);h.append(r)
        for i in r:h[i].add(v)
        assert all(len({j in h[i] for i,j in K(q,2)})==2 for q in K(range(len(h)),5))
    common=set.intersection(*h[24:]);t=next(q for q in K(sorted(common),3) if all(j in h[i] for i,j in K(q,2)))
    if verbose:print('checked',len(h),'common first triangle',t)
    return h
if __name__=='__main__':
    for via in ((3,5),(4,4)):run(via)
