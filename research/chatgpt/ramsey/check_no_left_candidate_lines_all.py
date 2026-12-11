"""Compare the two optional-frame lines with the candidate sets throughout the cut."""
from collections import defaultdict
from check_no_left_optional_frame import reflect,geom,k,point,join,mirror_frame,X,Poly,QQ,data,pivot,combinations,Solver,cases

def run():
    rows=data();labs=['k - 1']+[l for l,_ in cases((0,1,2)) if l!='k**2 - 3'];assert len(rows)==len(labs)==16
    p,g=geom(k);xy=list(map(point,list(p)+[g(i,x) for i in range(3) for x in p]));(a,b),(c,e),(u,v)=[(xy[i],xy[j]) for i,j in mirror_frame(p,g)];fold=lambda x:reflect(x,a,c);P,S,N=map(fold,(u,b,e));D=reflect(N,c,S);W=reflect(a,S,N)
    factors={Poly(l,X,domain=QQ).monic() for l in labs if l!='generic'};skip=Poly(X**2-3,X,domain=QQ);pol={}
    for b,(A,B) in ((1,(D,W)),(-1,(P,N))):
        l,h,j=join(A,B);assert not (l*l+h*h).numer.as_expr().equals(0)
        for s,q in [(s,l*x+h*y+j) for s,(x,y) in enumerate(xy)]+[('norm',l*l+h*h)]:
            num=Poly(q.numer.as_expr(),X,domain=QQ);den=Poly(q.denom.as_expr(),X,domain=QQ);assert den.count_roots(0,2)==0;pol[b,s]=num
            if num:factors.update(z.monic() for z,_ in num.factor_list()[1] if z.count_roots(0,2)>int(z.eval(0)==0)+int(z.eval(2)==0))
    extra=sorted((z for z in factors if z!=skip and z not in {Poly(l,X,domain=QQ).monic() for l in labs if l!='generic'}),key=str);summary=defaultdict(list)
    for i,((ns,t),lab) in enumerate(zip(rows,labs,strict=True)):
        ids={e:i for i,e in enumerate(t,1)};cs=[[ids[e]*(3-2*b)] for e,b in t.items() if b and e!=pivot]
        for q in combinations(ns,4):
            v=[ids[e] for e in combinations(q,2) if e!=pivot];cs.extend((v,[-x for x in v]))
        with Solver(name='g4',bootstrap_with=cs) as sat:
            assert sat.solve(); bounds={};pred={}
            for b in (1,-1):
                must=set();may=set()
                for s in set(ns)-{9,17}:
                    ls=[b*ids[e] for y in (9,17) if (e:=tuple(sorted((s,y))))!=pivot];pred[b,s]=ls
                    if sat.solve(assumptions=ls):may.add(s)
                    if all(not sat.solve(assumptions=[-v]) for v in ls):must.add(s)
                bounds[b]=must,may
            w=16 if 16 in ns else 10;assert w in bounds[1][0] and {0,4}<=bounds[-1][0]
            if i==2:assert not sat.solve(assumptions=[-ids[10,14]]) and not sat.solve(assumptions=[ids[9,17]])
            for f in ([None]+extra if lab=='generic' else [Poly(lab,X,domain=QQ)]):
                def zero(q):return q.is_zero if f is None else q.rem(f).is_zero
                hits={b:{s for s in set(ns)-{9,17} if zero(pol[b,s])} for b in (1,-1)};assert all(not zero(pol[b,'norm']) for b in hits)
                status=tuple(bounds[b]==(hits[b],hits[b]) for b in (1,-1));summary[status].append((i,str(f)))
                # Can both line sets be realized at once in even one completion?
                clauses=[([v] if s in hits[b] else None) for (b,s),ls in pred.items() for v in ls];clauses=[c for c in clauses if c]+[[-v for v in ls] for (b,s),ls in pred.items() if s not in hits[b]]
                with Solver(name='g4',bootstrap_with=cs+clauses) as joint:possible=joint.solve()
                assert possible==(i in (2,8)) and status==((i in (2,6,8)),(i in (2,8)))
                print(i,str(f),status,'joint',possible,'lines',hits,'bounds',bounds)
    print('Classes/strata per status:',{key:len(v) for key,v in summary.items()})
if __name__=='__main__':run()
