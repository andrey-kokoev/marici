"""Exact swap source (separated triples). A square is checked at all four rows, not inferred from disjoint supports."""
from itertools import combinations
from collections import Counter
import json
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'results'
def analyze(k):
    rows=set(r for r in combinations(range(1,k+1),3) if min(y-x for x,y in zip(r,r[1:]))>=2);cross=set();opps=[];original=[]
    for r in sorted(rows):
        blue=sorted(set(range(1,k+1))-set(r));edges=[]
        for i,x in enumerate(r,1):
            for y in (x-1,x+1):
                end=tuple(sorted(set(r)-{x}|{y}));
                if end not in rows:continue
                j=blue.index(y)+1;cross.add((i,j));edges.append((i,j,x,y,end))
        for i,j,x,y,end in edges:
            if (i,j)!=(1,1):continue
            arms=[]
            for u,v,s,t,other in edges:
                if u!=2 or v==1:continue
                final=tuple(sorted(set(r)-{x,s}|{y,t}));
                if final in rows:arms.append(dict(companion=f'B{v}->R1',other=other,final=final,move=[s,t]))
            record=dict(row=r,first=end,move=[x,y],crossed_columns=[blue[0],r[1]],arms=arms)
            if k==7 and r==(1,4,7):original.append(record)
            if len(arms)>1 and any(z['companion']=='B3->R1' for z in arms):opps.append(record)
    assert cross=={(i,j) for i in (1,2,3) for j in range(i,i+k-5)};dr=Counter(i for i,j in cross);db=Counter(j for i,j in cross);counts=Counter('blue' if db[j]<dr[i] else 'red' if dr[i]<db[j] else 'tie' for i,j in cross);assert not counts['red'];return dict(width=k,rows=len(rows),red_partner_counts=dr,blue_partner_counts=db,rarer_on_distinct_encounters=counts,alternative_groups=len(opps),first=next(iter(opps),None),original=original)
if __name__=='__main__':
    runs=[analyze(k) for k in range(6,13)];(D/'ramsey_literal_rank_companion_transfer.json').write_text(json.dumps(runs,indent=1)+'\n');print([(r['width'],r['alternative_groups'],r['rarer_on_distinct_encounters']) for r in runs]);print(runs[1]['original'],next(r['first'] for r in runs if r['first']))
