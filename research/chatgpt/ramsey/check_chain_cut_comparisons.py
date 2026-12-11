"""Diagnose both histories from the chart-free cuts, without ID-based reads."""
from collections import Counter
from check_chain_pole_inverse import cuts


def reads(top,mid,low,m,o):
    a,h=m
    n,=low[h]-{a};b,=low[n]-{h};w,=low[a]&low[b]
    x,=(mid[o]&mid[a]);other,=mid[o]-{x}
    # Read only the removed slots' incidences with the five, plus mark tail.
    pair=mid[x]&set(low);single=mid[other]&set(low)
    lower=(pair=={a,b} and single=={w})
    # Upper read: determine whether each directed overlap edge is retained.
    C={i for i,r in mid.items() if len(r)==3};U=set(mid)-C;outside=set(top)-set(mid)
    pole,=[v for v in outside if not top[v]&set(mid)]
    arm={c:next(iter(top[c]&outside)) for c in C};mate={c:next(iter(mid[c]&U)) for c in C}
    assert set(arm.values())==outside-{pole}
    path=[a,h,n,b,w];shared=[(i,j) for i,j in zip(path,path[1:]+path[:1]) if i in C and j in C]
    assert len(shared)==2
    upper=sum(mate[j] in top[arm[i]] for i,j in shared)
    return lower,upper,(a,b),tuple(sorted(pair)),tuple(sorted(single))


def audit():
    from ramsey_forward_constructor import initial_pair,two_arm_step,shared_square
    from check_square_incidence_lift import select_band,lift
    seed,_=two_arm_step(initial_pair());stats=Counter()
    for a,ns in enumerate(seed):
        for h in ns:
            m=a,h;S=set(range(5));e,_,_=shared_square(seed,m);o,=[i for i in range(8) if i not in S and not e[i]&S];H,_=lift(e,select_band(e,m,S),(3,5));top=dict(enumerate(H))
            for _,mid,t in cuts(top,m,o,5,8):
                for _,low,tag in cuts(mid,m,t,4,5):
                    if tag is not None:continue
                    lower,upper,*_=reads(top,mid,low,m,o);stats[set(low)==S,lower,upper]+=1
    print('recorded, lower agrees, number of upper edges agreeing:',stats)

if __name__=='__main__':audit()
