"""Squares of red entries on the 19 exterior rows and seven neighbor columns. Incidence only: the rows do not say to fill a square."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
from ramsey_sheet_pair_source_control import ANCHORS, CODE, red


def run():
    rows = {v:{a for a in ANCHORS if red(v,a)} for v in range(1,ord(CODE[0])-62) if v not in ANCHORS}
    counts=Counter(); load=Counter({(v,a):0 for v,s in rows.items() for a in s}); squares=[]
    for u,v in combinations(rows,2):
        shared=rows[u]&rows[v]; counts[len(shared)]+=1
        for a,b in combinations(sorted(shared),2):
            assert not red(u,v) and not red(a,b)
            squares.append([u,a,v,b]); load.update([(u,a),(u,b),(v,a),(v,b)])
    return dict(pair_overlap=counts,squares=squares,faces_per_contact=Counter(load.values()),example_3_14=[s for s in squares if 3 in s[::2] and 14 in s[1::2]])

if __name__=='__main__':
    result=run(); dest=Path(__file__).resolve().parents[1]/'results/ramsey_sheet_red_rectangles.json';dest.write_text(json.dumps(result,indent=2)+'\n'); print(result)
