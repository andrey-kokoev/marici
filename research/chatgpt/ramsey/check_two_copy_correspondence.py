"""Compare outputs of compatible seed+copy charts. No cross-copy pins or target graph."""
from itertools import permutations,combinations,product
from collections import defaultdict,Counter
from check_two_mirror_center_patch import shape,copy,rows,red,cycle,pairs


from check_cga_isolated_root import canonical,P
from check_isolated_ordered_pullback import read,words,admissible

from reflected_relation_evidence import reasons,consistent_color

from reflected_field_evidence import Evidence,cli

def main():
    evidence=Evidence()
    groups=[copy((i,)) for i in range(4)];seed=set(shape);charts=[]
    for t in permutations(set(range(17))-{16,1},3):
        c=(16,1,*t)
        if all(red(c[i],c[j])==cycle(i,j) for i,j in pairs):charts.append(c)
    ws=[w for w in words() if admissible(w)];strong=defaultdict(set);obs=defaultdict(set);example={};e0=((-3,0),(0,3))
    for i,j in combinations(range(4),2):
        l,r=groups[i],groups[j];queries=list(product(set(l)-seed,set(r)-seed))
        pins=[]
        for x,y in combinations(sorted(seed|set(l)|set(r)),2):
            value=consistent_color(reasons(x,y))
            if value is not None:pins.append(((x,y),value))
        for c in charts:
            for a in rows(c,l):
                for b in rows(c,r):
                    m=dict(zip(shape,c))|a|b
                    if len(m)!=len(set(m.values())):continue
                    failed=[(*e,t) for e,t in pins if red(m[e[0]],m[e[1]])!=t]
                    evidence.add(f'copies {i},{j}',None,m,failed);fails={(u,v) for u,v,_ in failed}
                    for u,v in queries:
                        e=tuple(sorted((u,v)));val=red(m[u],m[v]);obs[e].add(val)
                        if not fails or fails=={e}:strong[e].add(val)
                        if e==e0:example.setdefault((c,val),(tuple(m[x] for x in l),tuple(m[x] for x in r),m[e[0]],m[e[1]]))
    assert len(obs)==54
    print('seed charts',len(charts),'counts',Counter(map(frozenset,obs.values())))
    print('with other local pins',Counter(frozenset(strong[e]) for e in obs));print('sample forced',next(((e,s) for e,s in strong.items() if len(s)==1),None));print('forced',[(e,s) for e,s in obs.items() if len(s)==1][:5]);c=next(c for c in charts if all((c,b) in example for b in (0,1)));print('same seed',c,'blue/red',example[c,False],example[c,True])

    return evidence

if __name__=='__main__':cli(main)
