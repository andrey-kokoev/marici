"""All reciprocal disjoint-rank square partners on the actual width-seven chart. Symbolic role addresses only; no guessed N evaluator."""
from itertools import combinations
from pathlib import Path
import json
rows=set(t for t in combinations(range(1,8),3) if min(y-x for x,y in zip(t,t[1:]))>=2)
def chart(a):
    ns=[b for b in sorted(rows) if sum(abs(x-y) for x,y in zip(a,b))==1];edges={}
    for b,c in combinations(ns,2):
        if any(y!=x and z!=x for x,y,z in zip(a,b,c)):continue
        d=tuple(y+z-x for x,y,z in zip(a,b,c))
        if d in rows:edges[b,c]=d
    def match(vs):
        if not vs:yield [];return
        b,*rest=vs
        for c in rest:
            if (b,c) in edges:
                for m in match([k for k in rest if k!=c]):yield [(b,c)]+m
    return dict(slides=ns,squares=[(b,c,d) for (b,c),d in edges.items()],pairings=list(match(ns)))
def run():
    a=(1,4,7);b=(2,4,7);charts={''.join(map(str,r)):chart(r) for r in sorted(rows)};ch=charts['147'];m,=ch['pairings'];pair=dict(m+[(v,u) for u,v in m]);assert pair[b]==(1,5,7);res={}
    for flip in [0,1]:
        def state(word):
            t=b;o=0
            for w in word:
                if w=='X':o^=1
                elif w=='Y':t=pair[t];o^=flip
            origin,=set(a)-set(t);dest,=set(t)-set(a);marks=[(dest,'B'),(origin,'R')];return dict(row=a,slide=t,marks=marks[::-1] if o else marks)
        out={w or 'I':state(w) for w in ('','X','Y','XY','YX','XX','YY')};assert out['XX']==out['YY']==out['I'] and out['XY']==out['YX'];res[flip]=out
    assert res[0]['Y']!=res[1]['Y'];out=dict(charts=charts,conditional_transports=res,scope='Y here exchanges slides, not established as BR/NN; marks are read on the original row.');p=Path(__file__).resolve().parents[1]/'results/ramsey_marked_147_partners.json';p.write_text(json.dumps(out,indent=1)+'\n');print([(r,len(v['slides']),len(v['pairings'])) for r,v in charts.items()]);print(ch,charts['247'],res[0]['Y'],res[1]['Y'])
if __name__=='__main__':run()
