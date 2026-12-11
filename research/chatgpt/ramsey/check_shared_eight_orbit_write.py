"""After either fork, rotate the old contacts through the marked frame.
Preserve current clique sizes and minimize new first links within the orbit.
No branch name, endpoint or comparison graph enters the selection."""
from itertools import combinations,product
from check_shared_eight_flag_fork import (step,clique_size,initial_pair,two_arm_step,
                                         shared_square,spoke_layer,complementing_turn)


def put(g,row):
    return [s|({len(g)} if j in row else set()) for j,s in enumerate(g)]+[row.copy()]


def sizes(g):
    return tuple(clique_size(g,set(range(len(g))),b) for b in (True,False))


def complete(h,C,U):
    first=len(h)-1; rot={x[i]:x[(i+1)%4] for x in (C,U) for i in range(4)}
    limit=sizes(h); options=[]
    for side,opposite in product((False,True),repeat=2):
        g=h; old=h[-1]; cost=0
        for i in range(1,4):
            old={rot[v] for v in old}
            links={first+k for k in range(i) if (opposite if i-k==2 else side)}
            cost+=len(links); g=put(g,old|links)
        if sizes(g)==limit: options.append((cost,side,opposite,g))
    low=min(cost for cost,*_ in options)
    win,=[g for cost,_,_,g in options if cost==low]
    return win,[(cost,side,opposite) for cost,side,opposite,_ in options]


def audit():
    p,_=two_arm_step(initial_pair()); g,C,U=shared_square(p,(0,1))
    out=[complete(put(g,r),C,U) for r,gain in step(g,C,U,0) if sum(gain)==1]
    # Comparison only. On the diagonal leg take one complete rotation orbit first.
    refs=[(spoke_layer(g,C,U),[8,9,10,11]),(complementing_turn(g,C,U)[0],[8,10,12,14])]
    for (h,opts),(ref,orbit) in zip(out,refs):
        labels=list(range(8))+orbit
        assert h==[{j for j,v in enumerate(labels) if v in ref[u]} for u in labels]
        print(sizes(h),'legal (first links, sides, opposites)',opts,'next first contacts',sorted(h[9]&set(range(9))))
    assert [x[1] for x in out]==[[(0,False,False),(2,False,True)],[(4,True,False)]]

if __name__=='__main__': audit()
