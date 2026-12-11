"""Select the two candidate sets at +-+ before assigning any missing top signs."""
from check_no_left_frame_triangles import reflect
from check_no_left_top_line_cells import geom,k,point,join,mirror_frame,X,Poly,QQ
from check_no_left_top_signs import data,pivot
from check_no_left_top_metric_tests import combinations,Solver
from check_free_cut_extensions import cases

def run():
    rows=data();labels=['k - 1']+[l for l,_ in cases((0,1,2)) if l!='k**2 - 3'];(cut,)= [i for i,(_,t) in enumerate(rows) if tuple(t[1,h] for h in (10,11,14))==(1,2,1)];ns,t=rows[cut];f=Poly(labels[cut],X,domain=QQ);assert f==Poly(X**2-16*X+9,X,domain=QQ)
    p,g=geom(k);xy=list(map(point,list(p)+[g(i,x) for i in range(3) for x in p]));(a,b),(c,e),(u,v)=[(xy[i],xy[j]) for i,j in mirror_frame(p,g)];fold=lambda x:reflect(x,a,c);P,S,N=map(fold,(u,b,e));D=reflect(N,c,S);W=reflect(a,S,N);E,T=9,17;assert e==xy[E] and reflect(c,S,N)==xy[T]
    def zero(q):
        assert not Poly(q.denom.as_expr(),X,domain=QQ).rem(f).is_zero
        return Poly(q.numer.as_expr(),X,domain=QQ).rem(f).is_zero
    def on_line(a,b):
        l,h,j=join(a,b);assert not (zero(l) and zero(h));return {s for s in ns if s not in (E,T) and zero(l*xy[s][0]+h*xy[s][1]+j)}
    selected={1:on_line(D,W),-1:on_line(P,N)};print('Frame lines:',selected);assert selected=={1:{14,16},-1:{0,4,15}}
    ids={e:i for i,e in enumerate(t,1)};cs=[[ids[e]*(3-2*b)] for e,b in t.items() if b and e!=pivot];
    for q in combinations(ns,4):
        vs=[ids[e] for e in combinations(q,2) if e!=pivot];cs.extend((vs,[-x for x in vs]))
    # Check the full incidence predicate, including necessity, for either sign of E/T.
    with Solver(name='g4',bootstrap_with=cs) as sat:
        states={(z,j) for z in (1,-1) for j in (1,-1) if sat.solve(assumptions=[z*ids[E,T],j*ids[14,16]])};assert states=={(1,-1),(-1,1),(-1,-1)}
        for z in (1,-1):
            base=[z*ids[E,T]];assert sat.solve(assumptions=base)
            for b,sel in selected.items():
                for s in set(ns)-{E,T}:
                    links=[b*ids[h] for y in (E,T) if (h:=tuple(sorted((s,y))))!=pivot];can=sat.solve(assumptions=base+links);assert can==(s in sel)
                    if can:assert all(not sat.solve(assumptions=base+[-v]) for v in links)
                for h in combinations(sorted(sel),2):
                    can_match=sat.solve(assumptions=base+[b*ids[h]]);assert can_match==(z==-1 and b==1 and h==(14,16))
    print('The line tests agree in every completion with the raw prefix and observations only.')

if __name__=='__main__':run()
