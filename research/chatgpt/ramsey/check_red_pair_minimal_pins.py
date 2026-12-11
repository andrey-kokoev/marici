"""Find smallest extra pin sets for one held-out pair. Baseline: three seed pentagons."""
from itertools import combinations,permutations
from check_two_copy_correspondence import shape,copy,rows,red,cycle,pairs,canonical,P,read,words,admissible

from reflected_relation_evidence import reasons,consistent_color

from reflected_field_evidence import Evidence,cli

def audit():
    evidence=Evidence()
    target=((1,4),(3,2));l,r=copy((0,)),copy((2,));patch=set(shape+l+r);ws=[w for w in words() if admissible(w)]
    pins=[]
    for u,v in combinations(sorted(patch),2):
        if (u,v)==target or any(u in g and v in g for g in (shape,l,r)):continue
        value=consistent_color(reasons(u,v))
        if value is not None:pins.append((u,v,value))
    bad=set();relax=[];good=[]
    for t in permutations(set(range(17))-{1,16},3):
        c=(16,1,*t)
        if not all(red(c[i],c[j])==cycle(i,j) for i,j in pairs):continue
        for a in rows(c,l):
            for b in rows(c,r):
                m=dict(zip(shape,c))|a|b;u,v=(m[z] for z in target)
                if u==v:continue
                fails=sum(1<<i for i,(p,q,f) in enumerate(pins) if red(m[p],m[q])!=f)
                distinct=len(set(m.values()))==len(m)
                evidence.add('distinct' if distinct else 'reuse',None,m,[pin for i,pin in enumerate(pins) if fails>>i&1])
                if distinct:
                    if red(u,v):good.append(fails)
                    else:bad.add(fails)
                elif not red(u,v):relax.append((fails,m))
    def fmt(s):return [(tuple(map(int,p)),tuple(map(int,q)),f) for i,(p,q,f) in enumerate(pins) if s>>i&1]
    for k in range(len(pins)+1):
        wins=[s for ids in combinations(range(len(pins)),k) if all(f&(s:=sum(1<<i for i in ids)) for f in bad) and any(not(f&s) for f in good)]
        if wins:
            print('pins',len(pins),'minimum',k,'sets',len(wins));
            for s in wins:print(fmt(s),'blue if reuse across copies',any(not(f&s) for f,m in relax))
            break
    relaxed_bad=bad|{f for f,_ in relax}
    for k in range(len(pins)+1):
        masks=[sum(1<<i for i in ids) for ids in combinations(range(len(pins)),k)]
        wins=[s for s in masks if all(s&f for f in relaxed_bad) and any(not(s&f) for f in good)]
        if wins:
            print('relaxed minimum',k,'sets',len(wins),'first',fmt(wins[0]));break
    ex=next((m for f,m in relax if not f),None);print('with all pins allowing reuse',None if not ex else (tuple(ex[z] for z in target),[(tuple(map(int,p)),tuple(map(int,q))) for p,q in combinations(sorted(ex),2) if ex[p]==ex[q]]))

    return evidence

if __name__=='__main__':cli(audit)
