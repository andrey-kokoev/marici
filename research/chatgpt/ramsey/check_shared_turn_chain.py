"""Try one overlap record: an oriented two-edge turn ending at the marked tail.
Readers have different domains. No reference writer or saved predecessor."""
from check_chart_free_chain import candidates
from check_chain_pole_inverse import cuts
from check_first_pga_pentagon_center import elem,conj,mul
from check_pga_oriented_square_band import bracket


def one(S):
    if len(S)!=1:raise ValueError('unresolved incidence')
    return next(iter(S))


def pent_turn(low,m):
    a,h=m;cyc=[a,h]
    while len(cyc)<5:cyc.append(one(low[cyc[-1]]-{cyc[-2]}))
    if len(set(cyc))!=5:raise ValueError('not a pentagon')
    P={v:elem([0]*i+[1]) for i,v in enumerate(cyc)};n=cyc[2];axis=mul(P[h],P[n]);reflect=lambda v:mul(axis,conj(P[v]))
    b=one({i for i in P if P[i]==reflect(a)});w=one({i for i in P if P[i]==reflect(i)})
    assert bracket(P[b],P[w],P[a])==bracket(P[a],P[h],P[n]);return b,w,a


def mid_turn(g,m,o):
    a,h=m;meet=g[o]&g[a];x=one(meet);y=one(g[o]-meet);b=one(g[x]-{a,o});w=one(g[y]-{o});return b,w,a


def high_turn(H,g,m):
    a,h=m;outside=set(H)-set(g);C={i for i in g if len(g[i])==3};U=set(g)-C
    mate={c:one(g[c]&U) for c in C};arm={c:one(H[c]&outside) for c in C}
    def prev(c):return one({v for v in C&g[c] if mate[c] in H[arm[v]]})
    w=prev(a);return prev(w),w,a


def mids(g,m,o):
    for _,low,t in cuts(g,m,o,4,5):
        if t is not None:continue
        try:
            if pent_turn(low,m)==mid_turn(g,m,o):yield low
        except (ValueError,KeyError):continue


def histories(H,m,o):
    for _,g,t in cuts(H,m,o,5,8):
        for low in mids(g,m,o):
            try:
                if mid_turn(g,m,o)==high_turn(H,g,m):yield g,low
            except (ValueError,KeyError):continue


def audit():
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)}
    for a,ns in seed.items():
        for h in ns:
            m=a,h;g=seed;seen={}
            def visit(G,o,R):
                v=(m,o,R,frozenset((i,j,j in links) for i,links in G.items() for j in G if i!=j));assert seen.setdefault(len(G),v)==v
            visit(g,None,pent_turn(g,m))
            for _ in range(2):
                o=len(g);M,=[v for v in candidates(g,4,8) if list(mids(v,m,o))==[g]];visit(M,o,mid_turn(M,m,o))
                H,=[v for v in candidates(M,5,13) if [q for q,_ in histories(v,m,o)]==[M]];visit(H,o,high_turn(H,M,m))
                back,= [q for q,_ in histories(H,m,o)];visit(back,o,mid_turn(back,m,o));g,=mids(back,m,o);visit(g,None,pent_turn(g,m))
    print('10 marks: one ordered triple agrees across both transitions; full double returns exact')

if __name__=='__main__':audit()
