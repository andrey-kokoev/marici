"""Second non-root seam with an explicit reversed tail pair (display records 18/24, transcript line 160171). Predict before enumerating fillings; do not change the candidate restriction."""
from itertools import combinations
from pathlib import Path
import json
from ramsey_sheet_pair_source_control import ANCHORS, CODE, red


def predict():
    displays = ['B B R B R B RB BR', 'B B R B R B BR RB']
    seam = {a for a,c in zip(ANCHORS, displays[0].split()) if c=='R'}
    tips = [a for a,c in zip(ANCHORS, displays[0].split()) if len(c)==2]
    rows = {v:{a for a in ANCHORS if red(v,a)} for v in range(1,ord(CODE[0])-62) if v not in ANCHORS}
    hits = {v:s for v,s in rows.items() if seam<=s and s.isdisjoint(tips)}
    candidates = set().union(*(s-seam for s in hits.values()))
    choices = {t:sorted(c for c in candidates if any({c,t}<=s for s in rows.values())) for t in tips}
    return dict(records=[18,24],display=displays,seam=sorted(seam),tips=tips,candidate_rows={v:sorted(s) for v,s in hits.items()},choices=choices)


def exposures(pred):
    from ramsey38_compare_support_fillings import boundary, forced, pool, rows, shelling
    count=0;exposed={t:0 for t in pred['tips']};present=exposed.copy()
    for extra in combinations(pool,5):
        s=forced.union(extra)
        if not all(any(r<=u for u in s) for r in rows) or not shelling(s):continue
        count+=1; b=boundary(s)
        for t in exposed:
            f=frozenset(pred['seam']+[t]);exposed[t]+=f in b;present[t]+=any(f<=u for u in s)
    assert count==7
    return dict(fillings=count, present=present, exposed=exposed)

if __name__=='__main__':
    p=predict();print('before fillings:',p,flush=True);p['comparison']=exposures(p);print(p['comparison']);(Path(__file__).resolve().parents[1]/'results/ramsey_swap_companion_second_mark.json').write_text(json.dumps(p,indent=2)+'\n')
