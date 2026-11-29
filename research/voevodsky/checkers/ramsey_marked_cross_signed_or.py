"""Conditional readout of two static square rows, not an assertion that request signs are displacements. Resolve only against the full marked square."""
from itertools import combinations
from collections import Counter
from pathlib import Path
import json
D=Path(__file__).resolve().parents[1]/'results'
def pos(r,k):
    bs=sorted(set(range(1,k+1))-set(r));return {**{('R',j):c for j,c in enumerate(r,1)},**{('B',j):c for j,c in enumerate(bs,1)}}
def reading(red,blue,axis):
    def resolve(P,Q):
        low=[axis*(Q[red]-P[red])>=0,axis*(Q[blue]-P[blue])<=0];return [*low,any(low)]
    return resolve

def scan(k):
    rs={r:pos(r,k) for r in combinations(range(1,k+1),3) if all(y-x>=2 for x,y in zip(r,r[1:]))};cts=Counter();example={};mir=lambda r:tuple(k+1-c for c in r[::-1]);dualrank=lambda v:(v[0],(4 if v[0]=='R' else k-2)-v[1]);
    for r,P in rs.items():
        tok={v:t for t,v in P.items()};steps=[(x,y) for x in r for y in (x-1,x+1) if tuple(sorted(set(r)-{x}|{y})) in rs];
        for x,y in steps:
            for u,v in steps:
                if len({x,y,u,v})!=4:continue
                end=tuple(sorted(set(r)-{x,u}|{y,v}));Q=rs.get(end);
                if Q is None:continue
                pairs=[(tok[x],tok[v]),(tok[u],tok[y])];plain=[reading(*m,1)(P,Q) for m in pairs];anch=[reading(*m,y-x)(P,Q) for m in pairs];ref=[reading(*map(dualrank,m),1)(rs[mir(r)],rs[mir(end)]) for m in pairs];
                assert plain[0][:2]==plain[1][:2][::-1] and plain[0][2]==plain[1][2];assert all(z[2] for z in anch);assert all(a[:2]==[not b[0],not b[1]] for a,b in zip(plain,ref));cts['cases']+=1;cts['different_lowers']+=int(plain[0]!=plain[1]);cts['or_false']+=int(not plain[0][2]);cts['reflected_or_differs']+=int(ref[0][2]!=plain[0][2]);
                if k==8 and r==(1,5,8) and (x,y)==(1,2) and u==5:example[str(v)]=dict(start=r,end=end,red_slides=[(x,y),(u,v)],pairs=pairs,XY=plain[0],YX=plain[1],reflected_XY=ref[0],anchored_XY=anch[0])
    return dict(width=k,counts=cts,example=example)
if __name__=='__main__':
    old=json.loads((D/'ramsey_literal_rank_companion_transfer.json').read_text())[2]['first'];runs=list(map(scan,range(6,13)));assert set(runs[2]['example'])=={str(a['move'][1]) for a in old['arms']};out=dict(order=['No red-','No blue+','OR'],scope='Hypothetical lower readout on marked reference displacements between rows; counts distinguish directed first slide, second slide and start corner.',runs=runs);(D/'ramsey_marked_cross_signed_or.json').write_text(json.dumps(out,indent=1)+'\n');print(runs[2]);print([dict(r['counts']) for r in runs])
