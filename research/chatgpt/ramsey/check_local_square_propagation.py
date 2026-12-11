"""Set a link only when a clause has one unknown literal. No fill enumeration."""
from itertools import combinations, permutations
from ramsey_forward_constructor import initial_pair,two_arm_step,shared_square
from check_square_incidence_lift import select_band,lift


def trial(old,target,roles,cycles,m):
    V=set(old)|set(roles);e=lambda i,j:tuple(sorted((i,j)));truth={e(i,j):j in old[i] for i,j in combinations(old,2)};cs=[]
    def clause(links,v):cs.append([(e(i,j),v) for i,j in links])
    def edge(i,j,v):clause([(i,j)],v)
    for k,v in zip(target,(False,True)):
        for q in combinations(V,k):clause(combinations(q,2),v)
    a,h=m
    if cycles:
        prior,other=cycles
        for i,j in zip(other,other[1:]+other[:1]):edge(i,j,True)
        for rest in permutations(V-{a,h},3):
            p=(a,h)+rest
            if p not in (prior,other):clause(zip(p,p[1:]+p[:1]),False)
    for z,required in roles.items():
        for v,sign in required.items():edge(z,v,sign)
    while True:
        writes={}
        for c in cs:
            if any(truth.get(k)==v for k,v in c):continue
            un=[(k,v) for k,v in c if k not in truth];assert un
            if len(un)==1:
                k,v=un[0];assert writes.setdefault(k,v)==v
        if not writes:break
        truth.update(writes)
    return truth,len(V)*(len(V)-1)//2-len(truth)


def audit():
    seed,_=two_arm_step(initial_pair());low=dict(enumerate(seed));summary=set()
    for a in low:
        for h in low[a]:
            n,=low[h]-{a};b,=low[n]-{h};w,=low[a]&low[b];prior=(a,h,n,b,w);m=a,h;o,x,y=5,6,7
            # Boundary has a centre and two slots. x denotes the fourth corner.
            roles={o:{**{v:False for v in low},x:True,y:True},x:{},y:{}}
            p,gap=trial(low,(3,4),roles,(prior,(a,h,n,b,x)),m)
            eight,_,_=shared_square(seed,m);assert all((j in eight[i])==sign for (i,j),sign in p.items())
            # Upper boundary: pole and one distinct arm per corner. No spoke
            # row is given. Compile each directed square edge into an incidence.
            C={v for v,r in enumerate(eight) if len(r)==3};U=set(range(8))-C;mate={c:next(iter(eight[c]&U)) for c in C};arms={c:9+i for i,c in enumerate(sorted(C))};pole=8
            sq=(b,w,a,x);roles={pole:{v:False for v in range(8)}}
            for i,c in enumerate(sq):roles[arms[c]]={**{v:v==c for v in C},mate[sq[(i+1)%4]]:True,pole:True}
            q,gap2=trial(dict(enumerate(eight)),(3,5),roles,None,m)
            ref,_=lift(eight,select_band(eight,m,set(low)),(3,5));assert all((j in ref[i])==s for (i,j),s in q.items());summary.add((gap,gap2))
            # Run the local writers again on each restored live input. Reference
            # matrices above are regression checks only, not writer arguments.
            from check_cycle_difference_chain import histories,midreads,difference
            def graph(values,N):return {i:{j for j in range(N) if i!=j and values[tuple(sorted((i,j)))]} for i in range(N)}
            state=low;seen={}
            def visit(G,tag,record):
                obs=m,tag,record,frozenset((i,j,j in r) for i,r in G.items() for j in G if i!=j);assert seen.setdefault(len(G),obs)==obs
            visit(state,None,(b,w,a))
            for _ in range(2):
                n,=state[h]-{a};b,=state[n]-{h};w,=state[a]&state[b];prior=(a,h,n,b,w)
                v,missing=trial(state,(3,4),{o:{**{i:False for i in state},x:True,y:True},x:{},y:{}},(prior,(a,h,n,b,x)),m);assert not missing
                M=graph(v,8);d=difference(M,m,o);visit(M,o,d)
                # Regenerate upper roles and their signs from the live square.
                C={i for i,r in M.items() if len(r)==3};U=set(M)-C;rs={pole:{i:False for i in M}}
                for i,c in enumerate(sorted(C)):
                    nxt,=[j for j in C-{c} if d.get(tuple(sorted((c,j))),0)==(1 if c<j else -1)]
                    spoke,=M[nxt]&U;rs[9+i]={**{v:v==c for v in C},spoke:True,pole:True}
                v,missing=trial(M,(3,5),rs,None,m);assert not missing
                H=graph(v,13);(back,_,d1),=histories(H,m,o);visit(H,o,d1);visit(back,o,d1)
                (state,_),=midreads(back,m,o);visit(state,None,(b,w,a));assert state==low
    print('unresolved links (lower,upper):',summary,'; ten marks, two complete returns')

if __name__=='__main__':audit()
