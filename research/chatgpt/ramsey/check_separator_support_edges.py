"""Can the fixed exterior-to-band contacts alone force the two corner implications?
Keep even the contacts to the rest of the fixed frame. Release six internal edges.
Test which subsets of their recorded colors suffice. Include old-only cliques.
"""
from itertools import combinations,product
from pysat.solvers import Solver
from check_separator_corner import predict,graph,state,up,marked_prefix


def audit(mark,band_only=False,contact_probe=None):
    seed={i:{(i-1)%5,(i+1)%5} for i in range(5)};tail,head=mark;h=graph(up(up(up(state(seed,mark,None)))))
    old=tuple(range(17));g={v:h[v]&set(old) for v in old};cycle,band=marked_prefix(g,old,mark);b,=(g[tail]&cycle)-{head};a,=(g[b]&cycle)-{tail};x,=(g[a]&g[tail]&band)-{b};y,=(g[b]&band)-cycle
    order=tuple(range(20));flip,sep=predict({v:h[v]&set(order) for v in order},order,mark)
    support={v for v in set(old)-band-{flip,sep} if y in g[v] and not band-cycle<=g[v]};V=sorted(band|support|{flip,sep,17,18,19,20,21,22});internal=list(combinations(sorted(support),2));pair=lambda i,j:tuple(sorted((i,j)))
    unknown=internal+[t for t in combinations(V,2) if t[1]>=21 or (band_only and len(set(t)&support)==1 and not set(t)&band)];var={t:k for k,t in enumerate(unknown,1)};cs=[]
    for k,col in [(4,True),(5,False)]:
        for q in combinations(V,k):
            es=list(combinations(q,2))
            if all((j in h[i])==col for i,j in es if (i,j) not in var):cs.append([(-1 if col else 1)*var[t] for t in es if t in var])
    triangle=[var[sep,21],var[sep,22],var[21,22],-var[x,21]];mins=[[],[]];witness=[]
    with Solver(bootstrap_with=cs) as s:
        if band_only:
            if contact_probe is not None:return contact_probe(s,h,support,sep,flip,b,var,triangle,mark,cs)
            results=[s.solve(assumptions=triangle+[var[t,21]]) for t in (b,20)]
            assert results==[True,True]
            endpoints=sorted({flip,sep,17,18,19,20});covers=[]
            for k in range(len(endpoints)+1):
                for sub in combinations(endpoints,k):
                    if any(r<=set(sub) for r in covers):continue
                    pins=[(1 if w in h[v] else -1)*var[pair(v,w)] for v in support for w in sub]
                    if all(not s.solve(assumptions=triangle+[var[t,21]]+pins) for t in (b,20)):covers.append(set(sub))
            assert set(map(frozenset,covers))=={frozenset({17,18,sep,v}) for v in (flip,20)}
            print(mark,'band only: counterexamples',results,'minimal additional endpoint sets',covers);return covers
        for t in (b,20):
            alts=[]
            for bits in product((False,True),repeat=len(internal)):
                pins=[(1 if bit else -1)*var[e] for bit,e in zip(bits,internal)]
                if s.solve(assumptions=triangle+[var[t,21]]+pins):alts.append({e for bit,e in zip(bits,internal) if bit!=(e[1] in h[e[0]])})
            witness.append(min(alts,key=len) if alts else None)
            out=mins[t==20]
            for n in range(7):
                for sub in combinations(internal,n):
                    r=set(sub)
                    if all(r&change for change in alts) and not any(c<=r for c in out):out.append(r)
    print(mark,'minimal fixed edges',mins,'closest changes',witness);return mins,witness

if __name__=='__main__':
    for i in range(5):
        for j in ((i+1)%5,(i-1)%5):
            audit((i,j));audit((i,j),True)
