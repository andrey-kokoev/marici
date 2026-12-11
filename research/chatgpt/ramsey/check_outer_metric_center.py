"""Ablate the two outer metric pins, with and without their home-copy relations."""
from itertools import permutations, combinations
from check_two_mirror_center_patch import shape,ws,w,copy,first,second,double,rows,depth_one,sq,red,cycle,pairs,read,canonical,P


from reflected_field_evidence import Evidence,cli

def audit():
    evidence=Evidence()
    left,right=copy((0,)),copy((3,));live=set(shape+first+second+left+right);patch=set(shape+first+second)
    metric=[(u,v) for u,v in combinations(sorted(live),2) if sum((a-b)**2 for a,b in zip(u,v))==4 and not read(u,v,ws)]
    inner=[e for e in metric if set(e)<=patch];outer=[e for e in metric if e not in inner];assert len(inner)==1 and len(outer)==2
    sides=[next(z for z in (left,right) if set(e)-patch<=set(z)) for e in outer];assert sides[0]!=sides[1]
    extra=[next(iter(set(e)-patch)) for e in outer];print('outer pins',outer)
    for x in [(-1,4),(2,3)]:
        for rest in permutations(range(1,17),3):
            c=(16,1,*rest)
            if len({frozenset(t*pow(4,k,17)%17 for k in range(4)) for t in c[1:]})!=4 or not all(red(c[i],c[j])==cycle(i,j) for i,j in pairs):continue
            if not all(red(0,c[i])==b for i,z in enumerate(shape) for b in read(x,z,ws)) or red(0,c[0])!=canonical(x):continue
            if any(not red(0,c[i]) for i,z in enumerate(shape) if sum((a-b)**2 for a,b in zip(x,z))==4):continue
            flags=[False]*4;free=False;seen=False
            for a in rows(c,first):
                for b in rows(c,second):
                    m=dict(zip(shape,c))|a|b
                    if len(set(m.values()))!=len(m) or m[x]!=0:continue
                    if any(red(m[double[i]],m[double[j]])!=cycle(i,j) for i,j in pairs if depth_one(double[i]) and depth_one(double[j])):continue
                    def ok(n,e):return red(n[e[0]],n[e[1]])
                    if not all(ok(m,e) for e in inner):continue
                    seen=True;evidence.add('inner patch',x,m)
                    for vs in permutations(set(range(17))-set(m.values()),2):
                        n=m|dict(zip(extra,vs));failed=[(*e,True) for e in outer if not ok(n,e)];evidence.add('free outer sites',x,n,failed);free|=not failed
                    for h in rows(c,sides[0]):
                        for k in rows(c,sides[1]):
                            n=m|h|k
                            if len(set(n.values()))!=17:continue
                            evidence.add('all home copies',x,n,[(*e,True) for e in outer if not ok(n,e)])
                            p,q=[ok(n,e) for e in outer];flags=[t or v for t,v in zip(flags,(True,p,q,p and q))]
            if seen:print(x,c,'both pins alone',free,'with home copies: neither, first, second, both',flags)

    return evidence

if __name__=='__main__':cli(audit)
