"""Project the common four-site clauses onto the three contact-fork signs."""
from itertools import combinations
from check_no_left_force_sites import QQ, observations


def clauses():
    a,b=[observations(k,(0,1,2))[1] for k in (QQ(4,3),QQ(7,4))];ids={e:i for i,e in enumerate(sorted(a),1)}
    t={e:a[e] if a[e]==b[e] else 0 for e in a};cs=set()
    for q in combinations(range(14),4):
        es=[e for e in combinations(q,2) if e!=(4,7)]
        for c in (1,2):
            if not any(t[e]==c for e in es):cs.add(frozenset((1 if c==1 else -1)*ids[e] for e in es if not t[e]))
    return cs,[ids[e] for e in [(5,8),(8,12),(1,9)]]


def project(cs,keep):
    from functools import lru_cache
    nodes=[(1000,0,0),(1000,1,1)]
    @lru_cache(None)
    def node(v,l,h):
        if l==h:return l
        nodes.append((v,l,h));return len(nodes)-1
    @lru_cache(None)
    def apply(op,a,b):
        if a>b:return apply(op,b,a)
        if a<=1:return (b if a else 0) if op=='and' else (1 if a else b)
        if a==b:return a
        x,l,h=nodes[a];y,i,j=nodes[b];v=min(x,y)
        if x!=v:l=h=a
        if y!=v:i=j=b
        return node(v,apply(op,l,i),apply(op,h,j))
    # Eliminate a variable as soon as all clauses containing it are combined.
    @lru_cache(None)
    def forget(a,v):
        x,l,h=nodes[a]
        if x>v:return a
        if x==v:return apply('or',l,h)
        return node(x,forget(l,v),forget(h,v))
    terms=[]
    for c in sorted(cs,key=lambda c:tuple(sorted(c))):
        a=0
        for x in c:a=apply('or',a,node(abs(x),int(x<0),int(x>0)))
        terms.append(({abs(x) for x in c},a))
    while vs:=(set.union(*(s for s,_ in terms))-set(keep)):
        def scope(v):return set.union(*(s for s,_ in terms if v in s))
        v=min(vs,key=lambda x:(len(scope(x)),x));group=[a for s,a in terms if v in s];remaining=scope(v)-{v}
        terms=[(s,a) for s,a in terms if v not in s];p=1
        for a in group:p=apply('and',p,a)
        terms.append((remaining,forget(p,v)))
    p=1
    for _,a in terms:p=apply('and',p,a)
    right,top,target=keep
    lit=lambda x:node(abs(x),int(x<0),int(x>0))
    want=apply('and',apply('or',lit(-right),lit(-target)),apply('or',lit(-top),lit(target)))
    assert p==want
    return 'right implies negative target; top implies positive target; no further restriction'

if __name__=='__main__':
    cs,keep=clauses();print(len(cs),flush=True);print(project(cs,keep))
