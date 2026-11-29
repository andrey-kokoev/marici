"""Compare the two labeled fillings selected by exposing one or the other source-marked tip. No relabeling. Test both the boundary outside faces containing the seam and the actual support of the replacement."""
from itertools import combinations
from pathlib import Path
import json
from ramsey38_support_ball_completion import rows,pool,forced,shelling
from ramsey38_compare_support_fillings import boundary,fmt
T=Path(__file__).resolve().parents[1]/'results'

def run():
    record=json.loads((T/'ramsey_literal_swap_seam.json').read_text());tips=record['tip_labels'];e=frozenset(json.loads((T/'ramsey_sheet_named_seam.json').read_text())['common_labels']);selected={t:[] for t in tips};n=0
    for extra in combinations(pool,5):
        s=forced.union(extra)
        if not all(any(r<=u for u in s) for r in rows) or not shelling(s):continue
        n+=1
        for t in tips:
            if e|{t} in boundary(s):selected[t].append(s)
    assert n==7 and all(len(v)==1 for v in selected.values());a,b=[selected[t][0] for t in tips];da,db=a-b,b-a;ba,bb=boundary(a),boundary(b);removed,added=ba-bb,bb-ba;stable=a&b
    # Is the replacement itself a pair of balls, glued to exactly the same faces of the stationary part?
    def contact(d):return {t&u for t in d for u in stable if t&u} 
    def maxima(ss):return {s for s in ss if not any(s<r for r in ss)}
    ca,cb=map(lambda d:maxima(contact(d)),(da,db));edgefaces=lambda s:{f for f in s if e<=f}
    return dict(tips=tips,seam=sorted(e),stationary_tetrahedra=fmt(stable),removed_tetrahedra=fmt(da),added_tetrahedra=fmt(db),removed_boundary=fmt(removed),added_boundary=fmt(added),fixed_boundary_triangles=fmt(ba&bb),seam_only_solid=da|db==edgefaces(da|db),seam_only_boundary=removed|added==edgefaces(removed|added),patch_vertices=sorted(set.union(*(set(s) for s in da|db))),patch_shellable=[bool(shelling(d)) for d in (da,db)],old_patch_contact=fmt(ca),new_patch_contact=fmt(cb),identical_interface=ca==cb,remove_first=dict(shellable=bool(shelling(stable)),missing_rows=fmt(r for r in rows if not any(r<=t for t in stable))),add_first=dict(shellable=bool(shelling(a|b)),missing_rows=fmt(r for r in rows if not any(r<=t for t in a|b)),seam_boundary=fmt(edgefaces(boundary(a|b)))))
if __name__=='__main__':
    out=run();(T/'ramsey_literal_swap_boundary_move.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
