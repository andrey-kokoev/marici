"""Uniform reverse trial: erase a pole and its first neighbours; retain only
maximum predecessors and deletions necessary at the upper target. No charts
or target-specific readers in the inverse. Reference writers only in audit."""
from itertools import combinations


def cuts(g,mark,tag,k,n):
    V=set(g);oldmark=set(mark);cert=set()
    edges={frozenset((v,w)) for v in V for w in g[v]}
    for q in combinations(V,k):
        isolated=edges.intersection(map(frozenset,combinations(q,2)))
        if len(isolated)==1:cert.update(isolated)
    for pole in V:
        old=V-{pole}-g[pole]
        if len(old)!=n or not oldmark<=old:continue
        if tag!=pole and tag not in old:continue
        if any(not e<=old and e not in cert for e in edges):continue
        yield pole,{v:g[v]&old for v in old},None if pole==tag else tag


def audit():
    from ramsey_forward_constructor import initial_pair,two_arm_step,shared_square
    from check_square_incidence_lift import select_band,lift
    seed,_=two_arm_step(initial_pair());counts=set()
    for a,ns in enumerate(seed):
        for h in ns:
            m=a,h;S=set(range(len(seed)));e,_,_=shared_square(seed,m);o,=[i for i in range(len(e)) if i not in S and not e[i]&S]
            high,_=lift(e,select_band(e,m,S),(3,5));g=dict(enumerate(high));paths=[]
            for pole,mid,t in cuts(g,m,o,5,8):
                for root,low,tag in cuts(mid,m,t,4,5):
                    if tag is None:paths.append((set(mid),set(low)))
            assert (set(range(len(e))),S) in paths
            counts.add((len(paths),len({frozenset(x) for x,y in paths}),len({frozenset(y) for x,y in paths})))
    print('per mark: full histories, different eights, different pentagons:',counts)

if __name__=='__main__':audit()
