"""Forward branch certificate; SAT only on single rows. No enumeration of Z,
no (X,Y,Z) solver. Verify that Z's only batch words left are 24 or 25."""
from check_release_shadow_triangles import rowsolver,run,K
from contextlib import ExitStack

g=run((3,5),False);F=set.intersection(*g[24:]);V=set(range(28))
with ExitStack() as stack:
    def row(d,f):
        s,v=rowsolver(g,f,d);stack.enter_context(s);return s,v
    x=row(6,F);y=row(7,F);z=row(0,set());
    def solve(row,first,miss):
        s,v=row;return s.solve(assumptions=[v[i] for i in first]+[-v[i] for i in miss])
    def cert(row,first,miss,t,b):
        assert solve(row,first,miss)
        assert all((j in g[i])==b for i,j in K(t,2))
        for h in t:assert not solve(row,first|({h} if not b else set()),miss|({h} if b else set()))
    assert not solve(z,{27},set());assert all(j not in g[i] for i,j in K(range(24,28),2))
    for hit,miss,other,fh,mh,p,q in [({26},set(),x,set(),{12},(0,17,19),(4,12,20)),({24,25},{4},x,set(),{12},(0,17,19),(4,12,20)),({24,25,4},set(),y,{25},set(),(2,3,25),(9,21,22))]:
        # 26 is already excluded before the split on 4.
        if 24 in hit:miss=miss|{26}
        for r,f,m in [(z,hit,miss),(other,fh,mh)]:cert(r,f,m,p,True);cert(r,f,m,q,False)
        print('Z meets',sorted(hit),'misses',sorted(miss),'incompatible with',('X' if other is x else 'Y'),'by',p,q)
