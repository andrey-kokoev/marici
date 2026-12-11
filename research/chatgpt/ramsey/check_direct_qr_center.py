"""Single QR copy + candidate center, no reserved labels from the RS/SA patch."""
from itertools import permutations,combinations
from check_two_mirror_center_patch import shape,copy,ws,rows,red,cycle,pairs,read,canonical,P


from reflected_field_evidence import Evidence,cli

def audit():
    evidence=Evidence()
    qr=copy((0,));base=set(shape+qr);candidates=((-1,4),(0,3));Z=(2,2)
    def pins(sites):
        tests=[]
        for u,v in combinations(sorted(sites),2):
            vs=read(u,v,ws)
            if sum((x-y)**2 for x,y in zip(u,v))==4:vs.add(True)
            if P in (u,v):vs.add(canonical(v if u==P else u))
            assert len(vs)<=1
            if vs:tests.append((u,v,vs.pop()))
        return tests
    checks={x:pins(base|{x}) for x in candidates};counts=[0,0];both=0;example=None;baseline=pins(base);extras=[(v if u==candidates[1] else u,b) for u,v,b in checks[candidates[1]] if candidates[1] in (u,v)];masks=[];s_labels=set()
    for rest in permutations(range(2,16),3):
        c=(16,1,*rest)
        if not all(red(c[i],c[j])==cycle(i,j) for i,j in pairs):continue
        for r in rows(c,qr):
            m=dict(zip(shape,c))|r
            if 0 in m.values():continue
            if all(red(m[u],m[v])==b for u,v,b in baseline):
                s_labels.add(m[shape[3]]);masks.append(tuple(red(0,m[y])==b for y,b in extras))
            ok=[]
            for i,x in enumerate(candidates):
                n=m|{x:0};failed=[(u,v,b) for u,v,b in checks[x] if red(n[u],n[v])!=b];evidence.add('QR',x,n,failed)
                passes=not failed;ok.append(passes);counts[i]+=passes
            if all(ok):
                both+=1
            if ok[0] and example is None:example=(c,tuple(m[z] for z in qr),m[Z])
    for k in range(len(extras)+1):
        bad=next((ids for ids in combinations(range(len(extras)),k) if not any(all(mask[i] for i in ids) for mask in masks)),None)
        if bad is not None:print('baseline',len(masks),'minimal failed center requirements',[(tuple(map(int,extras[i][0])),extras[i][1]) for i in bad]);break
    print('S labels',sorted(s_labels));print('assignments by candidate',counts,'common',both,'example',example)

    return evidence

if __name__=='__main__':cli(audit)
