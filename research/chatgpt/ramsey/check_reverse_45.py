"""Reverse the ordered witness; also check whether the colors identify its peak."""
from itertools import combinations
from check_color_selected_moves import trial, H, key, audit
from check_24_peak_embedding import m, edge


def reverse(t):
    sites,colors=t
    p=sites[:17]
    return p,{key(x,y):colors[key(x,y)] for x,y in combinations(p,2)}


def peaks(t):
    sites,e=t
    fours=[sum(1<<i for i in g) for g in combinations(range(24),4)
           if all(not e[key(sites[i],sites[j])] for i,j in combinations(g,2))]
    seen=set(); answers=set()
    def visit(drop):
        if drop in seen:return
        seen.add(drop)
        f=next((f for f in fours if not f&drop),0)
        if drop.bit_count()==7:
            if not f:answers.add(drop)
            return
        opts=f or (((1<<24)-1)^drop)
        while opts:
            bit=opts&-opts;visit(drop|bit);opts-=bit
    visit(0);return answers

for side in (True,False):
    p,old,labels=trial(side)
    for q in ((3,-4),(5,-4)):
        fresh=[H(q,x) for x in p if H(q,x) not in p]; sites=p+fresh
        k=next(k for k in (1,3) if all(edge(m[k*labels[x]%17],m[k*labels[y]%17])==v for (x,y),v in ((tuple(pair),v) for pair,v in old.items())))
        names={x:m[k*labels[x]%17] for x in p};names.update(zip(fresh,sorted(set(range(24))-set(names.values()))))
        def paint():return {key(x,y):edge(names[x],names[y]) for x,y in combinations(sites,2)}
        t=sites,paint(); r=reverse(t);audit(*r,4,4);assert r==(p,old)
        a,b=fresh[:2];names[a],names[b]=names[b],names[a];u=sites,paint();audit(*u,4,5)
        assert u!=t and reverse(u)==r
        ans=peaks(t);assert sum(1<<i for i in range(17,24)) in ans
        print(side,q,'deleted positions (1-based)',[[i+1 for i in range(24) if d>>i&1] for d in sorted(ans)],'distinct targets with same reverse verified')
