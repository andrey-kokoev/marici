"""Retain the written tip-owner row and test the other mate's exterior.
No catalogue input. Derive residual clique clauses with 15--16 first.
"""
from itertools import combinations
from check_mate_batch_symmetry import g,orig,H,p,wire_footprints
from check_source_boundary_write import inherited_tip
V=set(range(14));tip=inherited_tip(g,set(range(8)));src=next(v for v in g[p] if g[v]&g[p]==orig[1]&g[p]);assert tip in orig[1] and tip in orig[2];print('tip',tip,'owner source',src,'owner exterior',sorted(orig[1]&H))
# Keep the unchanged 16, and keep both batch links of the next mate as in the writer.
old,_=wire_footprints(g,orig,(4,5));base=[r-{16} for r in old[:16]];F=set(range(16))-H;first=(old[16]&F)-{src};second=F-first
for size,b in [(3,True),(4,False)]:
    covered=second if b else first
    clauses={frozenset(q)&H for q in combinations(sorted(set(range(16))-covered),size) if all((j in base[i])==b for i,j in combinations(q,2))};mini=sorted(sorted(s) for s in clauses if not any(t<s for t in clauses));print('require at least one',not b,'in',mini)
for k in range(7):
    for q in combinations(sorted(H),k):
        try:h,tr=wire_footprints(g,[orig[0],orig[1],(orig[2]-H-{src})|set(q)],(4,5))
        except ValueError:continue
        print('valid exterior',q,'batch first links',[(i,j) for i,j in combinations(range(14,17),2) if j in h[i]])
