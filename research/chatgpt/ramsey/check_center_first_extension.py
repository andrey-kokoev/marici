"""Compare candidate centers by adding one outside vertex at a time. No reference graph."""
from itertools import permutations,combinations
from check_two_mirror_center_patch import shape,ws,copy,first,second,rows,red,cycle,pairs,read,canonical,P


from reflected_field_evidence import Evidence,cli

def audit():
    evidence=Evidence()
    patch=set(shape+first+second);live=set(shape).union(*(copy(w) for w in ws if len(w)==1));out=sorted(live-patch)
    def pin(x,y):
        vals=read(x,y,ws)
        if sum((a-b)**2 for a,b in zip(x,y))==4:vals.add(True)
        if P in (x,y):vals.add(canonical(y if x==P else x))
        assert len(vals)<=1;return next(iter(vals),None)
    tests=[(x,y,b) for x,y in combinations(sorted(patch),2) if (b:=pin(x,y)) is not None]
    ext={z:[(y,b) for y in sorted(patch) if (b:=pin(z,y)) is not None] for z in out};models={x:[] for x in [(-1,4),(0,3)]}
    for t in permutations(range(2,16),3):
        c=(16,1,*t)
        if not all(red(c[i],c[j])==cycle(i,j) for i,j in pairs):continue
        for a in rows(c,first):
            for b in rows(c,second):
                m=dict(zip(shape,c))|a|b
                if len(set(m.values()))!=len(m) or not all(red(m[x],m[y])==v for x,y,v in tests):continue
                for x in models:
                    if m[x]==0:
                        models[x].append(m);evidence.add('patch',x,m)
    print('patch assignments',{x:len(ms) for x,ms in models.items()})
    def fits(m,z,ts):return any(all(red(v,m[y])==b for y,b in ts) for v in set(range(17))-set(m.values()))
    for z,ts in ext.items():
        for x,ms in models.items():
            for m in ms:
                for v in set(range(17))-set(m.values()):
                    failed=[(z,y,b) for y,b in ts if red(v,m[y])!=b]
                    evidence.add('one-site extension',x,m|{z:v},failed)
        print('site',tuple(map(int,z)), 'surviving centers',[x for x,ms in models.items() if any(fits(m,z,ts) for m in ms)])
        for k in range(len(ts)+1):
            wins=[(sub,[x for x,ms in models.items() if any(fits(m,z,sub) for m in ms)]) for sub in combinations(ts,k)];wins=[r for r in wins if len(r[1])==1]
            if wins:
                sub,win=wins[0];print('  minimal',[(tuple(map(int,y)),b) for y,b in sub],win)
                for x,ms in models.items():
                    for m in ms:
                        ok={v for v in range(17) if all(red(v,m[y])==b for y,b in sub)};print(x,'unused qualifying labels',sorted(ok-set(m.values())))
                break

    return evidence

if __name__=='__main__':cli(audit)
