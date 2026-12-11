"""Identify the 1--16 exception on the old base, then test its reciprocal."""
from check_mate_batch_symmetry import A,g,H,p
from check_pivot_preparation import pentagon_bags
from check_batch_a_capacity import capacity,sys
from ramsey_batch_links import wire_footprints
from itertools import product
N=g[p];parts=pentagon_bags(g,N);singles=set.union(*(s for s in parts if len(s)==1));mates={v for v in singles if g[v]&singles};src={j:next(v for v in mates if A[j]&N==g[v]&N) for j in (15,16)}
print('parts',parts,'sources',src,'copied first contacts',[(j,sorted(A[j]&N)) for j in src]);print('tip contact in old source',[(v,12 in g[v]) for v in mates]);
for j in (15,16):
    for i in sorted(A[j]&N):
        rows=[s&set(range(14)) for s in A[14:]];rows[j-14].remove(i)
        try:
            out,tr=wire_footprints(g,rows,(4,5));print('omit',i,j,'mate link',16 in out[15],'forced',tr.forced.get((15,16)))
        except ValueError as e:print('omit',i,j,'rejected',e)
for change15,change16 in product((False,True),repeat=2):
    target=[s.copy() for s in A]
    for j,i,on in [(15,src[16],change15),(16,src[15],change16)]:
        if on:target[j].remove(i);target[i].remove(j)
    try:
        out,tr=wire_footprints(g,[s&set(range(14)) for s in target[14:]],(4,5));print('changes',change15,change16,'exact',out==target,'internal',[(i,j,j in out[i],tr.forced.get((i,j)),tr.copies.get((i,j))) for i,j in [(14,15),(14,16),(15,16)]])
    except ValueError as e:print('writer rejected',e);out=None
    best=capacity(target,sys.argv[1]);print('fixed batch max',max((v[0] for v in best.values()),default='no extension'))
    if out is not None and out!=target:
        best=capacity(out,sys.argv[1]);print('writer batch max',max((v[0] for v in best.values()),default='no extension'))
