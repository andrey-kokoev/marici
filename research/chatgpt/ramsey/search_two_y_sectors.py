from itertools import combinations
from check_three_necessary import base,matrix,constraints
from check_guard_row_pairs import row_masks
from search_free_quartet import formula
from pysat.solvers import Solver


def frame(p_hits=2):
    f=matrix(base()[0]);f[7,14]=False
    for j in range(15,23):f[14,j]=j<=16;f[13,j]=17<=j<17+p_hits
    return f


def ypairs(f):
    g=[{j for j in range(15) if j!=i and f[tuple(sorted((i,j)))]} for i in range(15)];rows=[r for r in row_masks(g) if r>>13==2];rows.sort(key=lambda r:tuple(r>>i&1 for i in range(13)));out=[]
    for ix,r in enumerate(rows):
        for t in rows[ix:]:
            yes=[i for i in range(15) if (r&t)>>i&1];no=[i for i in range(15) if not (r|t)>>i&1]
            for b in (False,True):
                if b and any(f[e] for e in combinations(yes,2)):continue
                if not b and any(not any(f[e] for e in combinations(q,2)) for q in combinations(no,3)):continue
                out.append((r,t,b))
    return out


def pins(I,pair):
    r,t,b=pair
    return [I[i,j]*(1 if rr>>i&1 else -1) for j,rr in [(15,r),(16,t)] for i in range(13)]+[I[15,16]*(1 if b else -1)]


def sort_groups(C,I,a,p_hits=2):
    for j in (15,*[j for j in range(17,22) if j!=16+p_hits]):
        g=[]
        for i in range(13):
            u,v=I[i,j],I[i,j+1];C.append(g+[-u,v]);a+=1;C.extend([g+[u,v,a],g+[-u,-v,a]]);g=[-a]
    return a


def find_cover(G):
    L=constraints(range(24),G);ds=set()
    with Solver(bootstrap_with=[[(1 if b else -1)*(e[0]+1) for e,b in cl] for cl,w in L if w[1]<15]) as s:
        for m in s.enum_models():
            r={i for i in range(23) if i+1 in m};ds.add(frozenset(w[:-1] for cl,w in L if all((e[0] in r)!=b for e,b in cl)))
    ds=sorted(ds,key=lambda d:(len(d),sorted(d)));small=[]
    for d in ds:
        if not any(h<=d for h in small):small.append(d)
    def rec(ds,k):
        if not ds:return []
        if not k:return None
        for q in sorted(ds[0],key=lambda q:(-sum(q in d for d in ds),q)):
            z=rec([d for d in ds if q not in d],k-1)
            if z is not None:return [q]+z
    for k in (1,2,3):
        z=rec(small,k)
        if z:return z


def prep(pair,p_hits=2):
    f=frame(p_hits);r,t,b=pair;f[15,16]=b
    for i in range(13):f[i,15]=bool(r>>i&1);f[i,16]=bool(t>>i&1)
    C,I,D=formula(f);a=max(abs(i) for c in C for i in c)
    for j in range(17,22):
        if j==16+p_hits:continue
        g=[]
        for i in range(13):
            u,v=I[i,j],I[i,j+1];C.append(g+[-u,v]);a+=1;C.extend([g+[u,v,a],g+[-u,-v,a]]);g=[-a]
    L=[cl for cl,w in constraints(range(24),f) if w[-1]==23 and w[1]<15]
    return f,C,I,a,L


def blocker(t,f,I,a,L):
    guard=[]
    for q in t:
        for e in combinations(q,2):
            if e in f:assert f[e]==(len(q)==3)
            else:guard.append(I[e]*(-1 if len(q)==3 else 1))
    d={(i,23):a+i+1 for i in range(23)};ids={**I,**d};cs=[[(1 if b else -1)*ids[e] for e,b in cl] for cl in L];cs.extend(guard+[(-1 if len(q)==3 else 1)*d[i,23] for i in q] for q in t)
    return cs,a+23


def omit_four(f,I):
    from check_split_first import host
    G=host();assert all(G[e]==b for e,b in f.items())
    return [i*(-1 if G[e] else 1) for e,i in I.items() if e not in ((9,20),(18,22))]


def run(pair,steps=50,budget=100000,exclude=False,p_hits=2):
    f,C,I,a,L=prep(pair,p_hits);proof=[]
    if exclude:C.append(omit_four(f,I))
    with Solver(name='cadical195',bootstrap_with=C) as s:
        for st in range(steps):
            s.conf_budget(budget);z=s.solve_limited()
            if not z:return z,proof
            m=set(s.get_model());F={**f,**{e:i in m for e,i in I.items()}};t=find_cover(F)
            if not t:
                print('COUNTEREXAMPLE',[tuple(i for i in range(j) if F[i,j]) for j in range(15,23)],flush=True);return True,proof
            cs,a=blocker(t,f,I,a,L);s.append_formula(cs);proof.append(t)
    return 'incomplete',proof
