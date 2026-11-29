"""Score selected parent pair using the pinned blade rule, then independent legality."""
from r37_seam_blade_holdout import *
rows=tuple(tuple(i for i in range(9) if m>>i&1) for m in [261,66,66,132,321]);codes=(33,129);read=reader(rows);pred=[[read(c,g,m) for g,m in panel] for c in codes];sep=(4,(1,3));j=panel.index(sep)
print('locked',rows,[a[j] for a in pred],flush=True)
for c,a in zip(codes,pred):
 assert check(graph(9,rows,c),16383,3,7);assert all(not check(graph(9,rows,c^(1<<k)),16383,3,7) for k in range(10) if c>>k&1)
 assert a==[direct(rows,c,g,m) for g,m in panel]
 print('singleton moves',[(g,m) for (g,m),ok in zip(panel,a) if ok and len(m)==1], 'legal doubles',sum(ok for (g,m),ok in zip(panel,a) if len(m)==2))
print('double differences',[(g,m) for (g,m),a,b in zip(panel,*pred) if len(m)==2 and a!=b]);
for p in permutations(range(5)):
 for flip in (False,True):
    rr=tuple(tuple(sorted(8-x if flip else x for x in rows[p[k]])) for k in range(5));rd=reader(rr);t=tuple(sorted(p.index(i) for i in sep[1]));g=5 if flip else 4
    for c,a in zip(codes,pred):
        z=sum(1<<k for k,(x,y) in enumerate(P) if c>>P.index(tuple(sorted((p[x],p[y]))))&1);assert rd(z,g,t)==a[j]
print('240 direct verdicts, 480 relabeling checks passed')
