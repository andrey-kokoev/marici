"""Exact next-row control within one fixed ordinary distance pattern. Keep
ALL embeddings of the input into the partial ring; project the free signs
incident to each candidate vertex. This is a search control, not a selector."""
from itertools import product
from search_seed_ring42_path import V,dist,ring_constraints,Solver

def next_rows(D,src):
    spec=ring_constraints(frozenset(D));out=set()
    if spec is None:return out
    ex,cs,N=spec
    with Solver(name='cadical195',bootstrap_with=cs) as s:
        def visit(dom,f,pins):
            if not dom:
                if not s.solve(assumptions=pins):return
                for u in set(V)-set(f.values()):
                    base=set();unknown=[]
                    for i,v in f.items():
                        e=tuple(sorted((u,v)))
                        if e in ex:unknown.append((i,ex[e]))
                        elif dist(*e) in D:base.add(i)
                    for bits in product((False,True),repeat=len(unknown)):
                        if s.solve(assumptions=pins+[l*(1 if b else -1) for (_,l),b in zip(unknown,bits)]):out.add(frozenset(base|{i for (i,_),b in zip(unknown,bits) if b}))
                return
            i=min(dom,key=lambda j:(dom[j].bit_count(),j));pool=dom[i]
            while pool:
                bit=pool&-pool;pool^=bit;u=bit.bit_length()-1;rest={j:w&~bit&N[j in src[i]][u] for j,w in dom.items() if j!=i}
                if all(rest.values()):visit(rest,{**f,i:u},pins+[ex[e]*(1 if j in src[i] else -1) for j,v in f.items() if (e:=tuple(sorted((u,v)))) in ex])
        visit({i:(1<<43)-2 for i in range(len(src))},{},[])
    return out
