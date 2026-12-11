"""Refine ordered pairs by intermediate-member counts; use symmetries only as a final control."""
from itertools import combinations, permutations, product
from collections import Counter
from ramsey_rooted_mark_orbits import key


def run(h,k):
    n=len(h);V=range(n);P=list(product(V,repeat=2));E=list(combinations(V,2));keys=sorted({key(h[x],h[y]) for x,y in E})
    idx={(x,y):keys.index(key(h[x],h[y])) for x,y in E};constraints=[(bad,[idx[p] for p in combinations(q,2)]) for size,bad in ((3,1),(k,0)) for q in combinations(V,size)]
    bits=next(b for b in product((0,1),repeat=len(keys)) if all(any(b[i]!=bad for i in ix) for bad,ix in constraints))
    mark={(x,y):2 if x==y else bits[idx[tuple(sorted((x,y)))]] for x,y in P};color=dict(mark);levels=[color]
    while True:
        sig={(x,y):(color[x,y],tuple(sorted(Counter((color[x,z],color[z,y]) for z in V).items()))) for x,y in P}
        ids={v:i for i,v in enumerate(dict.fromkeys(sig.values()))};new={p:ids[s] for p,s in sig.items()}
        if len(set(new.values()))==len(set(color.values())):break
        color=new;levels.append(color)
    G=[p for p in permutations(V) if all(mark[p[x],p[y]]==mark[x,y] for x,y in E)]
    orbit={(x,y):min((p[x],p[y]) for p in G) for x,y in P}
    print('order',n,'partition sizes',[len(set(l.values())) for l in levels],'ordered pair orbits',len(set(orbit.values())))
    assert all((orbit[p]==orbit[q])==(color[p]==color[q]) for p in P for q in P)
    if n==8:
        for y in V:
            if y and mark[0,y]==1:
                print('root +1, target',h[y],'counts 00,01,10,11',*[sum((mark[0,z],mark[z,y])==s for z in V if z not in (0,y)) for s in product((0,1),repeat=2)],'stage ids',[l[0,y] for l in levels])
        for target in (-4,-2,2):
            y=h.index(target);paths=[(h[a],h[b]) for a,b in permutations(set(V)-{0,y},2) if mark[0,a]==mark[a,b]==mark[b,y]==1];print('three-link detours to',target,paths)
        # Give a concrete second-round coordinate if round one collides.
        s=levels[1];a,b=h.index(-4),h.index(-2)
        for pattern in sorted({(s[0,z],s[z,y]) for z in V for y in (a,b)}):
            sets=[[h[z] for z in V if (s[0,z],s[z,y])==pattern] for y in (a,b)]
            if len(sets[0])!=len(sets[1]):print('separating pattern',pattern,'witness sets',sets);break

if __name__=='__main__':
    run([1,-1,-2,2,3],3);run([1,-1,-2,2,3,-3,-4,4],4)
