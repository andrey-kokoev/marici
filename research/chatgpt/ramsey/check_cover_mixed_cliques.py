"""Mixed case: four named old triples suffice. No 24-site completion or SAT library."""
from itertools import combinations
from check_cover_common_mark import frame


def transport(ref,g,mark):
    d={0:mark[0],1:mark[1],8:8,18:18,19:19}
    def options(i):return [j for j in g if j not in d.values() and len(ref[i])==len(g[j]) and all((k in ref[i])==(v in g[j]) for k,v in d.items())]
    def fill():
        if len(d)==len(g):return True
        _,i,opts=min((len(o),i,o) for i in set(ref)-d.keys() for o in [options(i)])
        for j in opts:
            d[i]=j
            if fill():return True
            del d[i]
        return False
    assert fill() and all((j in ref[i])==(d[j] in g[d[i]]) for i,j in combinations(ref,2));return d


def possible(cs,facts):
    # A signed literal is a contact to site abs(l)-1. Reduce old clique clauses.
    if any(-v in facts for v in facts):return False
    cs=[tuple(l for l in c if -l not in facts) for c in cs if not any(l in facts for l in c)]
    if not cs:return True
    c=min(cs,key=len)
    if not c:return False
    return any(possible(cs,{v}) for v in c)


def verify(g):
    def clique(q,y):return all((j in g[i])==y for i,j in combinations(q,2))
    def rules(V,y,k):return [tuple((1-2*y)*(i+1) for i in q) for q in combinations(sorted(V),k) if clique(q,y)]
    old=rules(g,1,3)+rules(g,0,4);pin={-1,-5,-14,19,20};assert clique((7,15,19),1) and clique((8,11),1)
    for q in [(0,7,9),(0,9,15),(4,8,13),(4,11,13)]:assert clique(q,0)
    for sign in (0,1):
        xp={-14,-20,9*(2*sign-1)};assert possible(old,xp)
        f=[{v for v in g if not possible(old,xp|{(v+1)*(1-2*y)})} for y in (0,1)]
        A=old+rules(f[0],0,3);B=old+rules(f[1],1,2)
        assert possible(A,pin) and possible(B,pin)
        assert not any(possible(A,pin|{v+1}) for v in (7,15));assert not possible(B,pin|{10})
        if not sign:assert not possible(A,pin|{10})
        else:
            assert {8,11}<=f[1]
            assert not any(possible(A,pin|{10,v+1}) for v in (8,11))

if __name__=='__main__':
    ref=frame((0,1));verify(ref)
    for i in range(5):
        for j in ((i+1)%5,(i-1)%5):transport(ref,frame((i,j)),(i,j));print((i,j),'verified')
