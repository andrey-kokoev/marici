"""Exact full-mark basis count and two-step observation ranks at grade 4 on 8 labels.
All ranks are over Q. No runtime measurements. The input is the verified 8->9 table.
"""
from collections import Counter
from fractions import Fraction
from pathlib import Path
import json
from ramsey_gain_antichain import independent


def rank(rows):
    pivots={}
    for row in rows:
        v={i:Fraction(x) for i,x in row.items() if x}
        while v:
            i=min(v);z=v[i]
            if i not in pivots:
                pivots[i]={j:q/z for j,q in v.items()};break
            for j,q in pivots[i].items():
                value=v.get(j,0)-z*q
                if value:v[j]=value
                else:v.pop(j,None)
    return len(pivots)


def main():
    layer=json.loads(Path(__file__).with_name('ramsey_shape_layer_8_9.json').read_text());G=layer['parent_adjacency'];a=layer['parent_grade'];b=layer['child_grade'];next_bins=[]
    for g,d in zip(layer['child_adjacency'],b):
        I=independent(g);M=[t for t in I if t.bit_count()==d];inc=sum(any(not t&m for m in M) for t in I);next_bins.append((len(I)-inc,inc))
    rows=[Counter() for _ in G];hist=[Counter() for _ in G]
    for i,j,w in layer['entries_parent_child_weight']:
        if a[i]!=4:continue
        f=b[j]-4;s,t=next_bins[j];rows[i][0]=1;rows[i][1+f]+=w;rows[i][3+2*f]+=s*w;rows[i][4+2*f]+=t*w;hist[i][f,s,t]+=w
    rows=[r for r in rows if r];hist=[r for r in hist if r]
    print('parents',len(rows),'ranks mass / through one / through two',*[rank([{i:v for i,v in r.items() if i<k} for r in rows]) for k in (1,3,7)])
    print('child arrow-count histogram: distinct rows, destination bins, rank',len({tuple(sorted(h.items())) for h in hist}),len(set().union(*hist)),rank(hist))

if __name__=='__main__':main()
