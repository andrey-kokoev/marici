"""Conditional audit: fix ONLY the two edge-end copies' defining contacts.
Quantify over every exterior footprint, the mutual link and seven unnamed
later vertices. Nothing here selects a write, its size, or a stopping point.
"""
from itertools import combinations,product
from check_boundary_orientation import matrix,legal
from check_preparation_rigidity import certified_unsat,reflection
from check_companion_side_growth import constraints,reduce_units
from test_seed_finish import forward_stages,before_preparation,run


def copy_frame(g,p,edge):
    # g includes entry p and the primary seed row, but neither copy.
    n=len(g);N=g[p]&set(range(p)); f=matrix(g)
    for x,v in zip(edge,(n,n+1)):
        f[p,v]=True
        f.update({(i,v):i in g[x] for i in N})
    return f


def local_count(f,n):
    V=range(n+2);cs=constraints(V,f);z,_=reduce_units(cs,{})
    E=sorted(set(combinations(V,2))-f.keys()-z.keys());count=[0,0]
    # Count local alternatives only for reporting; this result is not
    # passed to the extension test. Rows are named by their seed ends.
    for bits in product((False,True),repeat=len(E)):
        u={**z,**dict(zip(E,bits))}
        if all(any(u[e]==b for e,b in cl) for cl,_ in cs):count[u[n,n+1]]+=1
    return count


def escape(f,n,p,allowed,linked):
    f=dict(f);old=range(n+2);V=range(24);f[n,n+1]=linked
    def meet(i,j):return i!=j and f.get(tuple(sorted((i,j)))) is True
    # All four members of an old independent four already have four
    # common first contacts with p, using just the copy-frame pins.
    # Thus a later vertex meeting p must miss all four: impossible.
    full={i for i in old if meet(i,p) and sum(meet(i,k) and meet(k,p) for k in old)==4}
    assert any(all(f.get(e) is False for e in combinations(Q,2)) for Q in combinations(sorted(full),4))
    f.update({(p,j):False for j in V[n+2:]})
    ids={e:i+1 for i,e in enumerate(e for e in combinations(V,2) if e not in f)}
    cs=[[(1 if b else -1)*ids[e] for e,b in cl] for cl,_ in constraints(V,f)]
    # An escaping completion must differ from each allowed boundary
    # matrix on the 17 old vertices. It need not avoid any future row.
    for m in allowed:
        if all(m[e]==b for e,b in f.items() if e[1]<n+2):
            cs.append([(-1 if m[e] else 1)*i for e,i in ids.items() if e[1]<n+2])
    # Sort just the seven unnamed columns, by the old incidence bits.
    # p is constant on them and so can be dropped from the sorting keys.
    aux=len(ids)
    for j in V[n+2:-1]:
        guard=[]
        for i in old:
            if i==p:continue
            a,b=ids[i,j],ids[i,j+1];cs.append(guard+[-a,b]);aux+=1
            cs.extend((guard+[a,b,aux],guard+[-a,-b,aux]));guard=[-aux]
    return cs


def check():
    _,_,g=forward_stages(3,4,2);S=set(range(5));edge=(0,1);t=(3,5)
    h,p,_,_=before_preparation(g,S,edge,t);n=len(h)-2
    other,*_=before_preparation(g,{0,1,2,4,6},edge,t);reflection(h,(13,14,15,17),other)
    base=[r&set(range(n)) for r in h[:n]];f=copy_frame(base,p,edge)
    pi=dict(enumerate(range(24)))
    for a,b in ((0,1),(3,4),(5,8),(6,10),(7,12),(9,11),(15,16)):pi[a]=b;pi[b]=a
    def reflect(m):return {tuple(sorted((pi[i],pi[j]))):v for (i,j),v in m.items()}
    M=matrix(h);allowed=[M,reflect(M)]
    assert allowed[0]!=allowed[1] and all(all(m[e]==b for e,b in f.items()) for m in allowed)
    # Independent lower witnesses. Only their boundary restrictions, not
    # any of their later links, enter the escape formula.
    _,_,out,_=run(g,S,edge,t)
    for m,w in zip(allowed,[out,reflect(out)]):
        legal(w,24);assert all(w[e]==v for e,v in m.items())
    # For each copy alone, four bits remain; the sole residual clause
    # hits a specified pair of vertices on the exterior path.
    for s,hit in zip(edge,({7,8},{5,12})):
        single={e:b for e,b in f.items() if e[1]<n}
        single.update({(i,n):v for (i,j),v in f.items() if j==n+s})
        cs=constraints(range(n+1),single);z,_=reduce_units(cs,{})
        residual={frozenset((e,b) for e,b in cl if e not in z) for cl,_ in cs if not any(z.get(e)==b for e,b in cl)}
        assert residual=={frozenset(((i,n),True) for i in hit)}
        assert len(set(combinations(range(n+1),2))-single.keys()-z.keys())==4
    count=local_count(f,n);assert count==[144,29]
    print('Legal named boundary pairs [miss,meet]:',count,flush=True)
    for linked in (True,False):
        print('Mutual meet?',linked,'checked escape-proof steps:',certified_unsat(escape(f,n,p,allowed,linked)),flush=True)

if __name__=='__main__':check()
