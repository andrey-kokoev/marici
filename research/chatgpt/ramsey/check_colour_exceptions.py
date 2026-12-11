"""Canonical order-23 prefixes with no single failure common to all
trials that pass every test in the other class (two p-hits, two y-hits)."""
from check_split_first import host as red_host
from check_three_necessary import matrix,base,legal,constraints,combinations


def blue_hosts():
    f=matrix(base()[0]);f[7,14]=False
    rows=[(1,3,5,7,10,12,14),(0,1,2,4,7,10,11,14),(6,7,8,10,11,12,13),
          (0,4,5,7,8,9,13,17),(0,2,3,7,8,11,16,18),(0,2,3,5,6,7,9,11,16,17),
          (0,1,2,5,6,9,12,15,19),(0,1,2,3,4,5,6,8,11,12,15,18)]
    for j,r in enumerate(rows,15):f.update({(i,j):i in r for i in range(j)})
    yield f;yield {**f,(2,21):False}
    def swap(i):return 43-i if i in (21,22) else i
    g={tuple(sorted((swap(i),swap(j)))):v for (i,j),v in f.items()};g[2,21]=False
    yield g;yield {**g,(2,15):True}


def check_names(f):
    def trace(j):return tuple(f[i,j] for i in range(13))
    assert [j for j in range(15,23) if f[14,j]]==[15,16]
    assert [j for j in range(15,23) if f[13,j]]==[17,18]
    assert all(trace(j)<=trace(j+1) for j in (15,17,19,20,21))


def trial_check(f):
    from check_trace_switches import traces,LATE
    legal(f,23);L=constraints(range(24),f);bad=[]
    for r,h,b,pairs in traces(f):
        free=sorted(set(LATE)-b-h)
        for k in range(len(free)+1):
            for pick in combinations(free,k):
                tail=h|set(pick)
                if any(not tail.intersection(e) for e in pairs):continue
                row=r|tail
                failures={w for cl,w in L if all((e[0] in row)!=v for e,v in cl)}
                assert failures and all(w[1]>=15 and w[-1]==23 for w in failures)
                bad.append(failures)
    # Need two second tests even when all first tests are retained.
    pure=[d for d in bad if all(len(q)==5 for q in d)]
    assert any(a.isdisjoint(b) for a,b in combinations(pure,2))
    # Two particular second tests suffice even WITHOUT any extra first tests.
    options=set.union(*pure)
    pair=next((q,t) for q,t in combinations(sorted(options),2) if all(q in d or t in d for d in bad))
    print(len(bad),'trials; exact two-test certificate',pair)


def certificate(first):
    from check_spine_four import certified_drat
    f={e:b for e,b in red_host().items() if e[1]<15 or e[0] in (13,14)};V=range(23)
    I={e:i+1 for i,e in enumerate(e for e in combinations(V,2) if e not in f)};aux=len(I)
    def enc(cl,ids):return [(1 if b else -1)*ids[e] for e,b in cl]
    C=[enc(cl,I) for cl,w in constraints(V,f)]
    for j in (15,17,19,20,21):
        guard=[]
        for i in range(13):
            u,v=I[i,j],I[i,j+1];C.append(guard+[-u,v]);aux+=1
            C.extend([guard+[u,v,aux],guard+[-u,-v,aux]]);guard=[-aux]
    # Each row passes all tests in the opposite class. For each possible
    # common failure, at least one of its vertices must have a witness
    # for the opposite sign. The rows share no free trial contacts.
    L=[(cl,w) for cl,w in constraints(range(24),f) if w[-1]==23];D={}
    for k in (V if first else range(13,23)):
        d={(i,23):aux+i+1 for i in V};aux+=23;D[k]=d[k,23];ids={**I,**d}
        C.extend(enc(cl,ids) for cl,w in L if w[1]<15 or len(w)==(5 if first else 4))
    for cl,w in L:
        if w[1]<15 or len(w)!=(4 if first else 5):continue
        if not first and w[0]<13:continue  # the core row hits 0..12
        C.append(enc([(e,b) for e,b in cl if e[-1]!=23],I)+[(-1 if first else 1)*D[i] for i in w[:-1]])
    if first:
        F=red_host();C.append([(-1 if F[e] else 1)*v for e,v in I.items() if e!=(9,20)])
    else:
        for F in blue_hosts():C.append([(-1 if F[e] else 1)*v for e,v in I.items()])
    return certified_drat(C)


if __name__=='__main__':
    import sys
    from check_split_first import check
    check()
    hosts=[red_host(),{**red_host(),(9,20):True},*blue_hosts()]
    assert len({frozenset(e for e,b in F.items() if b) for F in hosts})==6
    for F in hosts:check_names(F)
    for F in hosts[2:]:trial_check(F)
    for side in sys.argv[1:]:
        assert side in ('first','second');print(side,certificate(side=='first'),flush=True)
