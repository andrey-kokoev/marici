"""Unrestricted extensions of the four certified order-40 witnesses.
Rows are on the retained host vertices, in increasing original index order.
Compare with the same 40 before the marked link was flipped."""
from check_batch_a_capacity import hosts,Path
from check_turn_above_40 import rows,Solver,bad_cliques
G=list(hosts(Path(__file__).resolve().parents[2]/'grothendieck'/'r55_42some.g6'))
for ix,a,b,cut in [(384,8,26,(22,35)),(384,9,27,(23,34)),(386,8,24,(20,35)),(386,9,25,(21,34))]:
    W=sorted(set(range(42))-set(cut));g=G[ix];orig=[{j for j,v in enumerate(W) if g[u]>>v&1} for u in W];oldrows=[{j for j,v in enumerate(W) if g[u]>>v&1} for u in cut]
    for flip in (False,True):
        h=[q.copy() for q in orig];i,j=W.index(a),W.index(b);assert j not in h[i]
        if flip:h[i].add(j);h[j].add(i)
        assert next(bad_cliques(h,5),None) is None
        def enum(H):
            result=[]
            with Solver(name='cadical195',bootstrap_with=rows(H)) as s:
                while s.solve():
                    z=s.get_model();assert len(z)==len(H);result.append({x-1 for x in z if x>0});s.add_clause([-x for x in z])
            return result
        def append(H,r):
            z=[q|({len(H)} if j in r else set()) for j,q in enumerate(H)]+[r];assert next(bad_cliques(z,5),None) is None;return z
        rs=enum(h);continued=[]
        for r in rs:
            z=append(h,r);further=enum(z);continued.append(len(further));
            for t in further:append(z,t)
        print(ix,(a,b),'flip',flip,'41 rows',len(rs),'42 rows per 41',continued,'old rows recovered',sum(r in rs for r in oldrows),flush=True)
