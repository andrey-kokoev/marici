"""Construct a 42-extension by searching a near-circulant family, NOT by
reading a target graph. First derive possible ordinary distance signs; embed
the constructed spoke source into the *partial* sign pattern. Then complete
the exceptional edges with the source contacts pinned. Coordinates 1..42
on Z/43, step-one and reflection pairs free. No fixed distance list, repair
list or source placement. No claim of preserving a [4,5] maximum prefix."""
from itertools import combinations as K
from functools import lru_cache
from pysat.solvers import Solver
from check_marked_round_trip import initial_pair,two_arm_step,shared_square,spoke_layer,entry_row,append_rows
from check_diagonal_double_twice import bad_cliques
V=tuple(range(1,43));dist=lambda i,j:min(abs(j-i),43-abs(j-i));E={e:i+22 for i,e in enumerate(e for e in K(V,2) if dist(*e)==1 or sum(e)==43)}
@lru_cache(None)
def bulk():
    # A five-set with no unit distance can translate away from the hole
    # and all exceptional reflection pairs: at most 5+10 bad translates.
    cs=set()
    for q in K(range(1,43),4):
        d=frozenset(dist(i,j) for i,j in K((0,)+q,2));
        if 1 not in d:cs.add(tuple(sorted(d)))
    with Solver(name='cadical195',bootstrap_with=[c for t in sorted(cs) for c in (list(t),[-d for d in t])]) as s:
        out=[]
        while s.solve():
            m=set(s.get_model());out.append(frozenset(d for d in range(2,22) if d in m));s.add_clause([(-d if d in m else d) for d in range(2,22)])
        return tuple(out)
def candidates():
    singles=set()
    for tail in K(range(2,43),3):
        ds=[dist(i,j) for i,j in K((0,1)+tail,2)];
        if ds.count(1)==1:singles.add(sum(1<<d for d in set(ds)-{1}))
    return [D for D in bulk() if not all(any(t&w==t for t in singles) for w in (sum(1<<d for d in D),sum(1<<d for d in set(range(2,22))-D)))]
@lru_cache(maxsize=4)
def ring_constraints(D):
    # First try only the reflection chord of maximum circular distance;
    # this is a search restriction, not a pinned edge color.
    ex={e:u for e,u in E.items() if dist(*e) in (1,21)};cs=set();N={}
    for b in (False,True):
        adj=[0]*43
        for i,j in K(V,2):
            if (i,j) in ex or (dist(i,j) in D)==b:adj[i]|=1<<j;adj[j]|=1<<i
        N[b]=adj
        def visit(q,free):
            if len(q)==5:
                clause=tuple(sorted(ex[e]*(-1 if b else 1) for e in K(q,2) if e in ex));cs.add(clause);return
            while len(q)+free.bit_count()>=5:
                bit=free&-free;free^=bit;i=bit.bit_length()-1;visit(q+(i,),free&adj[i])
        visit((),(1<<43)-2)
    if () in cs:return
    # Apply unit deductions before assigning seed coordinates. No target
    # matrix is sampled or matched. Unknown contacts are constrained by src.
    known=set()
    while True:
        live=[set(c)-{-i for i in known} for c in cs if known.isdisjoint(c)]
        if not all(live):return
        step={next(iter(c)) for c in live if len(c)==1}-known
        if not step:break
        known|=step
        if any(-a in known for a in step):return
    for e,u in ex.items():
        for b in (False,True):
            if u*(1 if not b else -1) in known:
                i,j=e;N[b][i]&=~(1<<j);N[b][j]&=~(1<<i)
    return ex,tuple(sorted(cs)),N

def finish(D,src):
    spec=ring_constraints(frozenset(D))
    if spec is None:return
    ex,cs,N=spec
    with Solver(name='cadical195',bootstrap_with=cs) as s:
        def chart(dom,f,pins):
            if not dom:
                if s.solve(assumptions=pins):return f,set(s.get_model())
                return
            i=min(dom,key=lambda i:(dom[i].bit_count(),i));avail=dom[i]
            while avail:
                bit=avail&-avail;avail^=bit;u=bit.bit_length()-1;d={j:w&~bit&N[j in src[i]][u] for j,w in dom.items() if i!=j}
                if all(d.values()):
                    a=pins+[ex[e]*(1 if j in src[i] else -1) for j,v in f.items() if (e:=tuple(sorted((u,v)))) in ex]
                    result=chart(d,{**f,i:u},a)
                    if result:return result
        result=chart({i:(1<<43)-2 for i in range(len(src))},{},[])
        if result:
            f,M=result;order=[f[i] for i in range(len(src))]+sorted(set(V)-set(f.values()));h=[r.copy() for r in src]
            def first(a,b):
                e=tuple(sorted((a,b)));return ex[e] in M if e in ex else dist(*e) in D
            assert all((j in src[i])==first(order[i],order[j]) for i,j in K(range(len(src)),2))
            for j in range(len(src),42):
                r={i for i in range(j) if first(order[i],order[j])};h.append(r)
                for i in r:h[i].add(j)
            assert next(bad_cliques(h,5),None) is None;return order,h

def schedule_45(h,src):
    # Keep the true source prefix. Schedule an additional first-four-free
    # phase in the searched completion. Order 24 is the known global bound.
    from pysat.card import CardEnc
    n=len(h);cs=[[-i-1 for i in q] for q in K(range(n),4) if all(j in h[i] for i,j in K(q,2))];cs.extend([[i+1] for i in range(len(src))]);vs=set(range(n))
    for size in range(24,len(src)-1,-1):
        with Solver(name='cadical195',bootstrap_with=cs+CardEnc.atleast(list(range(1,n+1)),size).clauses) as s:
            if not s.solve():continue
            m=set(s.get_model());take={i for i in vs if i+1 in m};assert len(take)==size;seq=list(range(len(src)))+sorted(take-set(range(len(src))))+sorted(vs-take)
            return size,seq
    raise AssertionError('illegal source prefix')

if __name__=='__main__':
    import json
    from pathlib import Path
    p,_=two_arm_step(initial_pair());eight,c,u=shared_square(p,(0,1));spoke=spoke_layer(eight,c,u);src=append_rows(spoke,[entry_row(spoke,set(range(5)),set(range(8)),(3,5))[0]]);assert len(src)==14
    C=candidates();print('bulk patterns',len(bulk()),'single-unit compatible',len(C),flush=True)
    for idx,D in enumerate(C):
        if idx%25==0:print('testing',idx,flush=True)
        result=finish(D,src)
        if result:
            order,h=result;size,seq=schedule_45(h,src);print('scheduled [4,5] order',size);out={'orders':[5,8,13,14,size,42],'ordinary_first_distances':sorted(D),'ring_coordinates_in_write_order':[order[i] for i in seq],'first_contacts_per_row':[[i for i in range(j) if seq[i] in h[seq[j]]] for j in range(42)]};Path(__file__).with_name('seed_ring42_path.json').write_text(json.dumps(out,indent=2)+'\n');print('verified',idx,'prefix',order[:13],'D',sorted(D),flush=True);break
    else:raise AssertionError('no path in family')
