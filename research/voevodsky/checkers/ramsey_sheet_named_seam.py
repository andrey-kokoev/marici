"""Trace the {5,14} seam flagged before the seven-filling comparison. Separate row incidence, simplex interpretation, and link in a minimum filling."""
from itertools import combinations
from collections import Counter
from pathlib import Path
import json
from ramsey_sheet_pair_source_control import red,ANCHORS
from ramsey38_support_ball_completion import rows,pool,forced,shelling

def run():
    supports={v:frozenset(a for a in ANCHORS if red(v,a)) for v in range(1,28) if v not in ANCHORS};assert set(supports.values())==rows
    seam=supports[12]&supports[22];assert seam=={5,14};hits={v:sorted(s) for v,s in supports.items() if seam<=s};assert set(hits)=={12,22}
    def link(ts):return tuple(sorted(tuple(sorted(t-seam)) for t in ts if seam<=t))
    raw=link(forced);types=Counter()
    for extra in combinations(pool,5):
        ts=forced.union(extra)
        if all(any(r<=t for t in ts) for r in rows) and shelling(ts):types[link(ts)]+=1
    assert sum(types.values())==7;profiles=[]
    for edges,k in sorted(types.items()):
        degrees=Counter(x for e in edges for x in e);end=sorted(x for x,d in degrees.items() if d==1);assert len(end) in (0,2) and max(degrees.values())==2;profiles.append(dict(edges=edges,fillings=k,location='boundary' if end else 'interior',boundary_triangles=[sorted(seam|{x}) for x in end]))
    return dict(source_session='01a05810-d01e-796d-9628-5f79ec531176',source_lines=[160218,160220,160225,160226,160228,160239,160252,160255],graph_rows=hits,common_labels=sorted(seam),common_columns=[ANCHORS.index(x)+1 for x in sorted(seam)],raw_link=raw,minimum_filling_links=profiles)
if __name__=='__main__':
    out=run();dest=Path(__file__).resolve().parents[1]/'results/ramsey_sheet_named_seam.json';dest.write_text(json.dumps(out,indent=2)+'\n');print(out)
