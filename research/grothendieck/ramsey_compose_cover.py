"""Compose a fixed-start-cover formula without classifying destination graphs."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import comb,factorial,prod
from pathlib import Path
import json
from ramsey_cover_forward import independent_sets
from ramsey_reachable_word_basis import aut,delete,grade

@lru_cache(None)
def tests(H):return tuple(independent_sets(H))

def tau(H,c):return min(len(H)-t.bit_count()+sum(v for s,v in c if t&s) for t in tests(H))

def steps(H,c):
    k=len(H)
    for D in tests(H):
        h=tuple(x|((D>>i&1)<<k) for i,x in enumerate(H))+(D,)
        for js in product(*(range(1 if D&s else n+1) for s,n in c)):
            counts=tuple((s,n-j) for (s,n),j in zip(c,js) if n>j)+tuple((s|1<<k,j) for (s,n),j in zip(c,js) if j)
            yield h,counts,prod(comb(n,j) for (_,n),j in zip(c,js))

def tails(H,c,k):
    # Last step: a support stays inside some minimum cover iff grade increases.
    # Instead classify by missing a maximum independent set. A maximum set
    # consists of T inside H plus every outside vertex avoiding T.
    mx=[t for t in tests(H) if len(H)-t.bit_count()+sum(v for s,v in c if t&s)==k]
    # IE by unions of maximum sets (represented by inside mask and type mask).
    unions={}
    for t in mx:
        b=sum(1<<i for i,(s,v) in enumerate(c) if not s&t);delta=Counter({(t,b):1})
        for (x,y),w in unions.items():delta[x|t,y|b]-=w
        for key,w in delta.items():unions[key]=unions.get(key,0)+w
        unions={key:w for key,w in unions.items() if w}
    total=inc=0
    for D in tests(H):
        allowed=sum(1<<i for i,(s,v) in enumerate(c) if not s&D)
        def choices(mask):return 1<<sum(v for i,(_,v) in enumerate(c) if mask>>i&1)
        total+=choices(allowed);inc+=sum(w*choices(allowed&~y) for (x,y),w in unions.items() if not x&D)
    return {'I':inc,'S':total-inc}

def compose(H,c,k,depth,initial=None):
    if depth==1:return {e:v for e,v in tails(H,c,k).items() if initial in (None,e)}
    out=Counter()
    for h,cc,w in steps(H,c):
        j=tau(h,cc);e='I' if j==k else 'S';assert j in (k,k+1)
        if initial is not None and e!=initial:continue
        for word,z in compose(h,cc,j,depth-1).items():out[e+word]+=w*z
    return out

def bulk_templates(n,k):
    # Group first-cover construction weights by initial (H, type counts).
    from ramsey_first_cover import classes,ways
    out=Counter()
    for C,H,o,parts,_ in classes(range(n),k):
        z=ways(o,parts)
        if z:out[tuple(H),tuple(sorted((s,v) for _,s,v in parts))]+=z
    return out

def reference(D):
    G={8:list(map(tuple,D['parent_adjacency'])),9:list(map(tuple,D['child_adjacency']))};gr={g:grade(g) for gs in G.values() for g in gs};P={n:[Counter() for g in G[n]] for n in (8,9)}
    for j,g in enumerate(G[8]):
        if gr[g]!=4:continue
        # Sum marked vertices with the same arrow BEFORE dividing by Aut.
        groups=Counter('I' if grade(delete(g,i))<4 else 'S' for i in range(8));P[8][j]=Counter({e:factorial(7)*m//aut(g) for e,m in groups.items()})
    for i,j,w in D['entries_parent_child_weight']:
        e='I' if gr[G[9][j]]>gr[G[8][i]] else 'S'
        for u,z in P[8][i].items():P[9][j][u+e]+=w*z
    two=sum(P[9],Counter());three=Counter()
    for g,pop in zip(G[9],P[9]):
        if not pop:continue
        I=tests(g);ms=[s for s in I if s.bit_count()==gr[g]];inc=sum(any(not m&s for m in ms) for s in I)
        for u,z in pop.items():three[u+'I']+=z*inc;three[u+'S']+=z*(len(I)-inc)
    return two,three

def main():
    # The IE readout is only an optimization of the last application.
    for H,c in [((),((0,3),)),((2,1),((0,1),(1,2),(2,1)))]:
        k=tau(H,c);last=Counter()
        for h,cc,w in steps(H,c):last['I' if tau(h,cc)==k else 'S']+=w
        assert last==Counter(tails(H,c,k))
    D=json.loads(Path(__file__).with_name('ramsey_shape_layer_8_9.json').read_text());expected=reference(D)
    out=[Counter(),Counter()]
    for k,e in [(3,'S'),(4,'I')]:
        for (h,c),w in bulk_templates(7,k).items():
            for j in range(2):
                for word,z in compose(h,c,k,j+2,e).items():out[j][word]+=w*z
    for a,b in zip(out,expected):assert a==b;print(sorted(a.items()),flush=True)

if __name__=='__main__':main()
