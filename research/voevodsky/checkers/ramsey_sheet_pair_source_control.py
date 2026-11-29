"""Replay the graphCode and ordered anchors from operator worksheet, transcript line 162268. One-based labels as in Excel."""
from itertools import combinations
from pathlib import Path
import json
CODE=r'ZGoXI_J?Ec@JScg@sa@o_OG\CP?IOd?KCQ?LA?WlH_@AC?i?@Ab?Ql?oY?AO'
ANCHORS=[1,5,11,14,15,20,23,27]
def red(i,j):
    assert i!=j
    hi,lo=max(i,j)-1,min(i,j)-1;pos=hi*(hi-1)//2+lo
    return bool((ord(CODE[1+pos//6])-63)&(1<<(5-pos%6)))
if __name__=='__main__':
    n=ord(CODE[0])-63;vertices=range(1,n+1);assert n==27 and not any(all(red(a,b) for a,b in combinations(q,2)) for q in combinations(vertices,3));pairs=[]
    for i,j in combinations(range(8),2):
        a,b=ANCHORS[i],ANCHORS[j];both=[v for v in vertices if v not in (a,b) and red(v,a) and red(v,b)];pairs.append(dict(columns=[i+1,j+1],anchors=[a,b],red=red(a,b),rows_with_two_red_contacts=both))
    out=dict(source_line=162268,anchors=ANCHORS,pairs=pairs);dest=Path(__file__).resolve().parents[1]/'results/ramsey_sheet_pair_source_control.json';dest.write_text(json.dumps(out,indent=2)+'\n');print([p for p in pairs if p['columns'] in ([1,2],[2,3],[2,4])]);
