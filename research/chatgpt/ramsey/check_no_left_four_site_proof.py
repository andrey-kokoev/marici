"""Generate a sign proof with named four-site witnesses for each deduction."""
from itertools import product
from check_no_left_force_sites import problem, QQ, observations, refute


def contact_test(k):
    ns,_,z,g=problem(k,ignore_contact=True);_,t=observations(k,(0,1,2))
    ids={e:i for i,e in enumerate(t,1)};a=ids[ns.index('gP'),ns.index('dP')];cs=[c for cc in g.values() for c in cc]
    return {(p,q) for p,q in product((1,-1),repeat=2) if not refute(cs+[(a*p,),(z*q,)])}


def proof(k,w):
    ns,_,z,groups=problem(k);_,t=observations(k,(0,1,2));names={i:ns[a]+'/'+ns[b] for i,(a,b) in enumerate(t,1)}
    cs=[(q,c) for q,cc in groups.items() for c in cc]
    def propagate(seed):
        facts={x:None for x in seed}
        while True:
            best=None
            for q,c in cs:
                if any(x in facts for x in c):continue
                left=[x for x in c if -x not in facts]
                if not left or len(left)==1:
                    deps=tuple(-x for x in c if -x in facts);key=(len(left),len(deps),q)
                    if best is None or key<best[0]:best=key,q,deps,left
            if best is None:return None
            _,q,deps,left=best;x=left[0] if left else 0;facts[x]=(q,deps)
            if not x:break
        need={0};out=[]
        for x,why in reversed(facts.items()):
            if x in need and why:
                q,deps=why;need.update(deps);out.append((x,q))
        return out[::-1]
    seed={w*z};blocks=[];lits={x for _,c in cs for x in c}
    while True:
        p=propagate(seed)
        if p is not None:blocks.append((None,p));break
        trials=[(p,x) for x in sorted(lits) if x not in seed and -x not in seed and (p:=propagate(seed|{x})) is not None]
        assert trials
        p,x=min(trials,key=lambda v:len(v[0]));blocks.append((x,p));seed.add(-x)
    show=lambda x:('+' if x>0 else '-')+names[abs(x)] if x else 'contradiction'
    print('Cut k =',k,'Assume',show(w*z))
    for x,p in blocks:
        print('  Test '+show(x) if x else '  Finish')
        for y,q in p:print('   ',','.join(ns[i] for i in q),'->',show(y))
        if x:print('  Thus',show(-x))
    return blocks

if __name__=='__main__':
    assert contact_test(QQ(4,3))=={(-1,1)}
    assert contact_test(QQ(7,4))=={(1,-1),(-1,1),(-1,-1)}
    proof(QQ(4,3),-1);proof(QQ(7,4),1)
