"""Render the induced-copy and forward construction tables at the first boundaries."""
from collections import Counter
from html import escape
from itertools import combinations
from math import comb, factorial
from pathlib import Path
import json
from ramsey_first_nonzero_boundary import seven_eight, bounded_step, canonical, induced, edges, cycle, labels, supports
from ramsey_gain_antichain import extend


def build():
    p,q,_,_=seven_eight();level={()}
    for _ in range(10):level=bounded_step(level,4)
    fam={2:[canonical((2,1))],4:list(map(canonical,[(2,1,8,4),(2,5,10,4),cycle(4)])),5:[canonical(cycle(5))],7:list(p),8:sorted(q,key=edges),10:sorted(level,key=lambda g:(edges(g),g))}
    names={2:['edge'],4:['2K2','P4','C4'],5:['C5'],7:['P'+str(i+1) for i in range(9)],8:['E'+str(edges(g)) for g in fam[8]],10:['T%03d'%i for i in range(1,314)]};descs={}
    for k,(template,_) in p.items():
        if template is None:descs[k]='C7';continue
        X,Y,b=template
        def fmt(m):return '{'+','.join(str(i) for i in range(5) if m>>i&1)+'}'
        descs[k]=f'C5 + edge xy; x: {fmt(X)}, y: {fmt(Y)}';assert b==1
    shapes={names[n][i]:{'n':n,'edges':edges(g),'adjacency_masks':g,'description':descs.get(g,names[n][i])} for n,gs in fam.items() for i,g in enumerate(gs)};tables={}
    for n,m in zip(fam,list(fam)[1:]):
        ps=fam[n];cs=fam[m];D=[[0]*len(cs) for p in ps];F=[[0]*len(cs) for p in ps];idx={g:i for i,g in enumerate(ps)}
        for j,c in enumerate(cs):
            for keep in combinations(range(m),n):
                i=idx.get(canonical(induced(c,keep)))
                if i is not None:D[i][j]+=1
            for i,p in enumerate(ps):
                f,r=divmod(D[i][j]*labels(c),comb(m,n)*labels(p));assert r==0;F[i][j]=f
            if m==n+1:assert sum(r[j] for r in D)==m
        if m==n+1:
            for p,row in zip(ps,F):assert row==[Counter(canonical(extend(p,s)) for s in supports(p))[c] for c in cs]
        tables[f'{n}-{m}']={'parents':names[n],'children':names[m],'induced':D,'forward':F}
    assert sum(not any(col) for col in zip(*tables['8-10']['induced']))==116
    return dict(shapes=shapes,tables=tables)


def tab(header,rows):
    return '<div class="wrap"><table><thead><tr>'+''.join('<th>'+escape(str(x))+'</th>' for x in header)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+escape(str(x))+'</td>' for x in row)+'</tr>' for row in rows)+'</tbody></table></div>'

def render(data):
    h=['<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Smallest Ramsey fillings: construction matrices</title><style>body{font:16px system-ui;max-width:90ch;margin:2em auto;padding:0 1em}table{border-collapse:collapse}td,th{border:1px solid #999;padding:.25em .6em;text-align:right}td:first-child{text-align:left}.wrap{overflow:auto;max-height:70vh}th{position:sticky;top:0;background:#eee;color:#111}summary{cursor:pointer}h2{margin-top:2em}</style><main><h1>Smallest Ramsey fillings: construction matrices</h1><p>D counts subsets of the child inducing the parent, not embeddings. F counts labeled completions of one fixed labeled parent on the old labels, with the added labels specified. Zeros in either matrix have the same meaning. Shapes are identified up to isomorphism. <a href="ramsey_boundary_incidence.json">Exact matrices and adjacency masks</a> · <a href="ramsey_first_nonzero_boundary.md">Construction proof</a>.</p>']
    for k,t in data['tables'].items():
        ps,cs,D,F=[t[x] for x in ('parents','children','induced','forward')];h.append('<h2 id="move-'+k+'">'+k.replace('-',' → ')+' labels</h2>')
        if k=='5-7':h.append('<p>The nine P shapes are defined in the next table. Both tables use the same row order for P1–P9 in the legend.</p>')
        if k=='7-8':h.append('<p>Cycle labels 0–4 are in cyclic order. The two extra vertices x and y are adjacent. E10, E11, E12 have 10, 11, 12 edges.</p>'+tab(['Parent','Description'],[(p,data['shapes'][p]['description']) for p in ps]))
        if len(cs)<20:
            h+=[tab(['Parent (D)',*cs],[[p,*r] for p,r in zip(ps,D)]),'<details><summary>Forward construction weights F</summary>'+tab(['Parent (F)',*cs],[[p,*r] for p,r in zip(ps,F)])+'</details>'];continue
        cols=list(zip(*D));nz=Counter(tuple(int(x>0) for x in col) for col in cols)
        h+=['<p>Summary by which parent types occur. The full matrices below preserve the exact multiplicities.</p>',tab(['Child contains these parents','Child shapes'],[(', '.join(p for p,b in zip(ps,key) if b) or 'none',v) for key,v in sorted(nz.items())])]
        for tag,mat in [('induced',D),('forward',F)]:h.append('<details><summary>All 313 child shapes: '+tag+' (transposed)</summary>'+tab(['Child',*ps],[[c,*col] for c,col in zip(cs,zip(*mat))])+'</details>')
    return '\n'.join(h+['</main></html>'])+'\n'

if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser();ap.add_argument('--export',action='store_true');ex=ap.parse_args().export
    root=Path(__file__).parent;d=build()
    for ext,text in [('json',json.dumps(d,separators=(',',':'))+'\n'),('html',render(d))]:
        path=root/('ramsey_boundary_incidence.'+ext)
        if ex:path.write_text(text,encoding='utf8')
        else:assert path.read_text(encoding='utf8')==text
    for k,t in d['tables'].items():print(k,t['induced'] if k!='8-10' else Counter(tuple(x>0 for x in col) for col in zip(*t['induced'])))
