"""Complete tail-coverage certificate: only named forbidden cliques, no child graph."""
from itertools import combinations,product
from check_cover_mixed_tail_chains import frame,transport,check


def verify(g):
    X,A,B=20,21,22
    def clause(q):
        y=len(q)==4;assert y or len(q)==5
        es=list(combinations(sorted(q),2));assert all((j in g[i])==y for i,j in es if j<X)
        return [((i,j),not y) for i,j in es if j>=X]
    def impossible(qs,pins):
        clauses=[clause(q) for q in qs]
        def close(z):
            while True:
                n=len(z);pending=[]
                for cl in clauses:
                    if any(z.get(e)==y for e,y in cl):continue
                    r=[(e,y) for e,y in cl if e not in z]
                    if not r:return True
                    if len(r)==1:e,y=r[0];z[e]=y
                    else:pending.append(r)
                if len(z)==n:break
            if not pending:return False
            e,_=min(pending,key=len)[0];return all(close({**z,e:y}) for y in (0,1))
        assert close(pins.copy())
    # Same X-only chains as the mixed proof. Check the facts needed below without fixing X--8.
    qr=[(X,*q) for q in [(0,8,14,19),(0,8,17,19),(1,9,13,19),(9,10,17),(14,15,17),(10,11,13,19),(3,11,14),(5,11,14),(2,8,9),(5,8,9),(8,9,10),(0,2,5,17),(0,2,14,19),(2,10,11,19)]]
    base={(v,X):0 for v in (0,1,13,19)};fx={**{v:0 for v in (3,5,10,15)},**{v:1 for v in (9,14,17)}}
    for v,y in fx.items():impossible(qr,{**base,(v,X):not y})
    base.update({(v,X):y for v,y in fx.items()});base[A,B]=0
    for ax,bx in [(0,0),(0,1),(1,1)]:
        z=base.copy()
        for R,color in [(A,ax),(B,bx)]:
            z.update({(i,R):0 for i in (0,4,13)});z.update({(i,R):1 for i in (18,19)});z[X,R]=color
            if not color:
                # R cannot meet 15, then must meet 5 and miss 7.
                qs=[(R,3,15,19),(R,X,1,3,13),(R,X,3,10,13),(R,1,10,15),(R,X,0,5,15),(R,5,7,19)]
                for v in (7,15):impossible(qs,{**z,(v,R):1});z[v,R]=0
            else:
                qs=[(X,R,9,17)]+[(R,*q) for q in [(0,3,8,17),(4,6,8,17),(3,6,9),(5,8,9),(2,8,9),(0,2,5,17)]]
                impossible(qs,{**z,(9,R):1});z[9,R]=0
        if ax==bx==0:impossible([(A,B,X,0,15)],z);continue
        if ax!=bx:
            # Under A--9 = Y, check(g) proved X--8 = Y and A misses 8 and 11.
            impossible(qr,{**base,(8,X):1,(11,X):0})
            impossible([(A,B,4,8,13),(A,B,4,11,13),(B,X,8,11)],
                       {**z,(8,X):1,(11,X):1,(8,A):0,(11,A):0})
            z[9,A]=0
        qs=[(A,B,0,9,i) for i in (7,15)]+[(R,7,15,19) for R in (A,B)]
        if ax==bx:
            qs += [(A,B,0,9,14)]
            for R in (A,B):qs += [(R,X,14,17)]+[(R,*q) for q in [(5,7,19),(0,2,5,17),(1,4,5,17),(1,2,18),(0,3,7,17),(3,15,19)]]
        impossible(qs,z)

if __name__=='__main__':
    g=frame((0,1));check(g);verify(g)
    for i in range(5):
        for j in ((i+1)%5,(i-1)%5):transport(g,frame((i,j)),(i,j))
    print('Remaining mixed and both equal-color cases passed on all ten marks.')
