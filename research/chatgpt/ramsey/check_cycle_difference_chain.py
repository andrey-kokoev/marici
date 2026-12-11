"""Check one directed square across the full chain. No reference charts."""
from check_lower_cycle_difference import candidates,difference,boundary,pent_turn
from check_chain_pole_inverse import cuts


def midreads(g,m,o):
    try:d=difference(g,m,o)
    except ValueError:return
    for _,low,t in cuts(g,m,o,4,5):
        if t is not None:continue
        b,w,a=pent_turn(low,m)
        for x in set(g)-set(low)-{o}:
            if d==boundary([b,w,a,x]):yield low,d


def histories(H,m,o):
    for _,M,t in cuts(H,m,o,5,8):
        if t is None:continue
        for low,d in midreads(M,m,o):
            C={v for v,ns in M.items() if len(ns)==3};U=set(M)-C;outside=set(H)-set(M);cycle=[m[0]]
            try:
                arm={c:one(H[c]&outside) for c in C};mate={c:one(M[c]&U) for c in C}
                for _ in range(4):
                    c=cycle[-1];cycle.append(one({v for v in C&M[c] if mate[v] in H[arm[c]]}))
            except (KeyError,ValueError):continue
            if cycle[-1]==cycle[0] and len(set(cycle))==4 and boundary(cycle[:-1])==d:yield M,low,d


def one(items):
    x,=items;return x


def audit():
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)}
    for a in seed:
        for h in seed[a]:
            m=a,h;g=seed;o=len(g);seen={}
            def check(G,tag,rec):
                v=m,tag,rec,{(i,j,j in ns) for i,ns in G.items() for j in G if i!=j};assert seen.setdefault(len(G),v)==v
            check(g,None,pent_turn(g,m))
            for _ in range(2):
                M=one(G for G in candidates(g,4,8) if [L for L,_ in midreads(G,m,o)]==[g]);d=difference(M,m,o);check(M,o,d)
                H=one(G for G in candidates(M,5,13) if [B for B,_,_ in histories(G,m,o)]==[M]);back,_,d1=one(histories(H,m,o));check(H,o,d1);check(back,o,d1)
                g,_=one(midreads(back,m,o));check(g,None,pent_turn(g,m))
    print('10 directed marks: full double round trip with directed-square agreement')

if __name__=='__main__':audit()
