"""One stage-blind PGA reader on the live marked graph; no saved pentagon.
Require unanimity of point identities, not a choice of coordinate chart."""
from collections import Counter
from itertools import permutations,combinations
from check_shared_turn_chain import candidates,cuts,mid_turn,high_turn, pent_turn


def read(g,m,o):
    a,h=m;allowed=set(g)-({o}|g[o] if o is not None else set());out=set();count=0
    if {a,h}<=allowed:
        for rest in permutations(allowed-{a,h},3):
            cyc=(a,h)+rest
            if not all((cyc[j] in g[cyc[i]])==(j-i in (1,4)) for i,j in combinations(range(5),2)):continue
            S=set(cyc);out.add(pent_turn({v:g[v]&S for v in S},m));count+=1
    return count,out


def audit():
    from ramsey_forward_constructor import initial_pair,two_arm_step,shared_square
    from check_square_incidence_lift import select_band,lift
    seed,_=two_arm_step(initial_pair());g0=dict(enumerate(seed));stats=Counter()
    for a,ns in enumerate(seed):
        for h in ns:
            m=a,h;V=set(g0);E,_,_=shared_square(seed,m);g=dict(enumerate(E));o,=[v for v in set(g)-V if not g[v]&V];H,_=lift(E,select_band(E,m,V),(3,5));top=dict(enumerate(H));wanted={pent_turn(g0,m)}
            for G,tag in [(g0,None),(g,o),(top,o)]:
                n,found=read(G,m,tag);assert found==wanted;stats['frames',len(G),n]+=1
            # Which of the previous chart-free cut histories does this reader reject?
            hits=0
            for _,mid,t in cuts(top,m,o,5,8):
                for _,low,tag in cuts(mid,m,t,4,5):
                    if tag is None and read(mid,m,o)[1]==read(low,m,None)[1]==wanted:hits+=1
            stats['reverse histories',hits]+=1
    print(stats)

if __name__=='__main__':audit()
