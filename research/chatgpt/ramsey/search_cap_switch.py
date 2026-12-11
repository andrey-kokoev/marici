"""Explore one three-hit-at-y branch. A timeout proves nothing."""
from search_free_quartet import formula, constraints, combinations
from check_double_cap_neutrals import y_frame
from check_trace_switches import switches
from pysat.solvers import Solver


def cover(f):
    L=constraints(range(24),f);ds=[]
    with Solver(bootstrap_with=[[(1 if b else -1)*(e[0]+1) for e,b in cl] for cl,w in L if w[1]<15]) as s:
        for m in s.enum_models():
            r={i for i in range(23) if i+1 in m};ds.append({w[:-1] for cl,w in L if not any((e[0] in r)==b for e,b in cl)})
    for q in sorted(min(ds,key=len)):
        other=[d for d in ds if q not in d]
        if other and (both:=set.intersection(*other)):return q,min(both)


def run(t,hit,steps=40,all_pairs=False):
    f=y_frame();f[12,14]=hit
    for j in range(18,23):f[13,j]=j<18+t;f[14,j]=False
    C,I,D=formula(f);a=max(abs(i) for c in C for i in c)
    for j in range(18,22):
        if j==17+t:continue
        guard=[]
        for i in range(13):
            u,v=I[i,j],I[i,j+1];C.append(guard+[-u,v]);a+=1;C.extend([guard+[u,v,a],guard+[-u,-v,a]]);guard=[-a]
    L=[cl for cl,w in constraints(range(24),f) if w[-1]==23 and w[1]<15]
    with Solver(name='cadical195',bootstrap_with=C) as s:
        for step in range(steps):
            s.conf_budget(200000);z=s.solve_limited()
            if not z:return z,step
            m=set(s.get_model());F={**f,**{e:i in m for e,i in I.items()}}
            P=switches(F)
            if P:
                j=min(P);T,Q=P[j][0][0],P[j][1][0]
            elif all_pairs and (pair:=cover(F)):
                j=None;T,Q=pair
            else:
                print('counterexample',[[i for i in range(j) if F[i,j]] for j in range(15,23)]);return True,step
            guard=[]
            for q,b in [(T,len(T)==3),(Q,len(Q)==3)]:guard.extend(I[e]*(-1 if b else 1) for e in combinations(q,2) if e in I)
            # Witness that neither clique is completed on this host.
            d={(i,23):a+i+1 for i in range(23)};a+=23;ids={**I,**d};s.append_formula([[(1 if b else -1)*ids[e] for e,b in cl] for cl in L])
            for q in (T,Q):s.add_clause(guard+[(-1 if len(q)==3 else 1)*d[i,23] for i in q]);
            print(step,j,T,Q,flush=True)
    return 'incomplete',steps
