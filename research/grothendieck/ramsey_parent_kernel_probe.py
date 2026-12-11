"""Check whether the full degree-refined stay/gain signature is a transition class.
All named extensions of one representative per triangle-free parent shape. No order cutoff on alpha.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations
from ramsey_r36_root_fractional import canonical

@lru_cache(None)
def rows(g):
    I=[0]
    for v,neighbors in enumerate(g):
        I += [s|(1<<v) for s in I if not s&neighbors]
    a=max(s.bit_count() for s in I)
    maxima=[s for s in I if s.bit_count()==a]
    return a,[(s,int(any(not(s&t) for t in maxima))) for s in I]

def extend(g,s):
    return tuple(h|(((s>>i)&1)<<len(g)) for i,h in enumerate(g))+(s,)

@lru_cache(None)
def profile(g):
    a,R=rows(g)
    return a,tuple(sorted(Counter((s.bit_count(),gain) for s,gain in R).items()))

def transitions(g):
    return Counter(profile(extend(g,s)) for s,_ in rows(g)[1])

def edges(g):
    return [(i,j) for i,j in combinations(range(len(g)),2) if g[i]>>j&1]

def joint_stays(g):
    a,R=rows(g);stay=[s for s,gain in R if not gain]
    near=[x for x,_ in R if x.bit_count()==a-1]
    # For a>=1: a negative new pair needs its union to hit every (a-1)-set.
    assert a>=1 and all(s or a==0 for s in stay)
    return (sum(not(s&t) for s in stay for t in stay),
            sum(all((s|t)&x for x in near) for s in stay for t in stay))

def two(K):
    c=Counter()
    for (a,terms),w in K.items():
        for (_,gain),n in terms:c[a+gain]+=w*n
    return sorted(c.items())

def main():
    level=[()];first=True
    for n in range(8):
        classes=defaultdict(list)
        for g in level:classes[profile(g)].append(g)
        bad=0;report=None
        for p,gs in classes.items():
            if len(gs)<2:continue
            g=gs[0];K=transitions(g)
            for h in gs[1:]:
                J=transitions(h)
                if J!=K:
                    bad+=1
                    if report is None or two(K)!=two(J):report=g,h,K,J
                    break
        print(n,len(level),len(classes),bad)
        if report and first:
            g,h,K,J=report;print('edges',edges(g),edges(h),'profile',profile(g));q=next(q for q in K if K[q]!=J[q]);print('target',q,'counts',K[q],J[q],'two-step grades',two(K),two(J));first=False
            for G,kernel in [(g,K),(h,J)]:
                counts=joint_stays(G);assert sum(counts)==dict(two(kernel))[profile(G)[0]]
                print('two stays by positive/negative new pair',counts)
            if two(K)!=two(J):break
        if n<7:level=sorted({canonical(extend(g,s)) for g in level for s,_ in rows(g)[1]})

if __name__=='__main__':main()
