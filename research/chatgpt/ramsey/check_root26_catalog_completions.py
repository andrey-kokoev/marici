"""Find every labeled completion of the fixed Exoo root-26 sides appearing in
McKay's 328 graphs or their complements. Color refinement separates every
vertex of each reference side. Thus a surviving candidate has at most one
side map, which is tested on all pairs before reading the cross relation."""
from collections import Counter
from itertools import combinations
from check_root26_cross_changes import V,H,M,E,hit
from search_r55_catalogue_extension import DATA,read6


def side_match(ref,actual):
    ns={v:{w for w in ref if w!=v and hit(v,w)} for v in ref};gs=[ns,actual];col=[{v:0 for v in g} for g in gs]
    for _ in range(len(ref)):
        sig=[{v:(c[v],tuple(sorted(c[w] for w in g[v]))) for v in g} for g,c in zip(gs,col)]
        if Counter(sig[0].values())!=Counter(sig[1].values()):return None
        ix={k:i for i,k in enumerate(sorted(set(sig[0].values())))};col=[{v:ix[k] for v,k in s.items()} for s in sig]
        if len(ix)==len(ref):break
    assert len(ix)==len(ref);inv={k:v for v,k in col[1].items()};mp={v:inv[k] for v,k in col[0].items()}
    return mp if all((v in ns[u])==(mp[v] in actual[mp[u]]) for u,v in combinations(ref,2)) else None

if __name__=='__main__':
    out=Counter();S=set(range(42));stats=Counter()
    for line in DATA.read_text().splitlines():
        g0=read6(line)
        for g in [g0,[S-{i}-r for i,r in enumerate(g0)]]:
            for p,A in enumerate(g):
                if len(A)!=len(H):continue
                B=S-{p}-A
                ma=side_match(H,{v:g[v]&A for v in A});
                if ma is None:continue
                mb=side_match(M,{v:g[v]&B for v in B})
                if mb is None:continue
                f=tuple((u,v) for u,v in E if (mb[v] in g[ma[u]])!=hit(u,v));out[f]+=1
    print('distinct labeled completions:',len(out));print(sorted(out.items(),key=lambda t:len(t[0])))
