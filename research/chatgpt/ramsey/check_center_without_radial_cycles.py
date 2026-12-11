"""Ablate radial-orbit restrictions. Local patch only; no completed graph or chart."""
from collections import defaultdict
from itertools import permutations,combinations
from check_two_mirror_center_patch import shape,ws,copy,first,second,double,rows,depth_one,red,cycle,pairs,read,canonical,P


from reflected_field_evidence import Evidence,cli

def audit():
    evidence=Evidence()
    copies=[copy(v) for v in ws if len(v)==1];live=set(shape).union(*copies);patch=set(shape+first+second)
    def length(u,v):return sum((a-b)**2 for a,b in zip(u,v))==4
    metric=[e for e in combinations(patch,2) if length(*e)]
    ordered=[(double[i],double[j],cycle(i,j)) for i,j in pairs if depth_one(double[i]) and depth_one(double[j])]
    pins={x:[(i,b) for i,z in enumerate(shape) for b in read(x,z,ws)]+[(i,True) for i,z in enumerate(shape) if length(x,z)]+[(0,canonical(x))] for x in live-set(shape)}
    stats=[defaultdict(set) for _ in range(3)];n=0
    for rest in permutations(range(2,16),3):
        c=(16,1,*rest)
        if not all(red(c[i],c[j])==cycle(i,j) for i,j in pairs):continue
        n+=1;seed=dict(zip(shape,c))
        for x,tests in pins.items():
            if not all(red(0,c[i])==bit for i,bit in tests):continue
            home,=(t for t in copies if x in t);hs=[h for h in rows(c,home) if h[x]==0]
            if not hs:continue
            stats[0][x].add(c)
            for h in hs:evidence.add('home',x,seed|h)
            for a in rows(c,first):
                for b in rows(c,second):
                    m=seed|a|b
                    if len(set(m.values()))!=len(m) or any((z==x)!=(v==0) for z,v in m.items()):continue
                    for h in hs:
                        if any((z in m and m[z]!=v) or (z not in m and v in m.values()) for z,v in h.items()):continue
                        full=m|h
                        failed=[(u,v,r) for u,v,r in ordered if red(m[u],m[v])!=r]+[(u,v,True) for u,v in metric if not red(m[u],m[v])]
                        evidence.add('ordered and metric',x,full,failed)
                        if failed:continue
                        stats[1][x].add(c)
                        failed=[(P,z,canonical(z)) for z,v in m.items() if z!=P and red(m[P],v)!=canonical(z)]
                        evidence.add('root',x,full,failed)
                        if not failed:stats[2][x].add(c)
    print('seed charts',n)
    for s in stats:print([(tuple(map(int,x)),len(cs)) for x,cs in sorted(s.items())])

    return evidence

if __name__=='__main__':cli(audit)
