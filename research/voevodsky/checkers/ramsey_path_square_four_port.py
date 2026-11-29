"""Exact clique tests, one-based bare labels; source catalogue/path IDs recorded separately."""
from itertools import combinations
from pathlib import Path
import json
from ramsey_retention_slice import decode,CAT
T=Path(__file__).resolve().parents[1]/'results';S=set(range(1,9));rows={t for t in combinations(sorted(S),3) if min(y-x for x,y in zip(t,t[1:]))>=2}
def squares():
    ss=set()
    for t in rows:
        opts=[(x,y) for x in t for y in [x-1,x+1] if tuple(sorted(set(t)-{x}|{y})) in rows]
        for (x,y),(u,v) in combinations(opts,2):
            if len({x,y,u,v})!=4:continue
            row=lambda old,new:tuple(sorted(set(t)-set(old)|set(new)));d=row([x,u],[y,v]);
            if d in rows:ss.add(tuple(sorted([t,row([x],[y]),row([u],[v]),d])))
    return sorted(ss)
def graph(path,base,ss,probe):
    g=base.copy();m=max(g)+1
    for i,row in enumerate(ss,m):
        g[i]=set(path[j-1] for j in row)
    if probe:g[m+4]={path[2]}
    g={i:set(a) for i,a in g.items()}
    for i in range(m,max(g)+1):
        for j in g[i]:g[j].add(i)
    return g
def cliques(g,k,red,limit=None):
    out=[]
    def visit(v,a):
        if len(v)==k:out.append(v);return
        for i,j in enumerate(a):
            if len(a)-i<k-len(v) or (limit and len(out)>=limit):break
            visit(v+[j],[h for h in a[i+1:] if (h in g[j])==red])
    visit([],sorted(g));return out
def check(g,limit=None):return dict(red=cliques(g,3,True,limit),blue=cliques(g,7,False,limit))
def firstpath(g):
    def go(v):
        if len(v)==8:return v
        for i in sorted(g if not v else g[v[-1]]):
            if i not in v and not g[i].intersection(v[:-1]):
                r=go(v+[i]);
                if r:return r
    return go([])
def run():
    p=sorted(S);base={i:S&{i-1,i+1} for i in p};named=[tuple(sorted([(1,5,8),(2,5,8),(1,x,8),(2,x,8)])) for x in (4,6)];arms={str(x):check(graph(p,base,sq,True)) for x,sq in zip((4,6),named)};print('named',arms,flush=True);allcases=[]
    for sq in squares():
        unused=sorted(S-set().union(*sq));pred=not any(min(b-a for a,b in zip(t,t[1:]))>1 for t in combinations(unused,3));w=check(graph(p,base,sq,False));allcases.append(dict(rows=sq,unused=unused,predict_legal=pred,actual_legal=not any(w.values()),witnesses=w))
    assert set(named)<=set(squares());src=CAT/'r37_22.g6'
    for idx,l in enumerate(src.read_text().splitlines()):
        raw=decode(l.strip());g={i:{j for j in range(len(raw)) if a>>j&1} for i,a in enumerate(raw)};v=firstpath(g)
        if v:break
    else:raise RuntimeError('no qualifying path')
    commit=dict(catalogue=src.name,record=idx,path=v);(T/'ramsey_path_square_selection.json').write_text(json.dumps(commit,indent=1)+'\n');assert not any(check(g,1).values());off=sorted(set(g)-set(v));a,b=next((a,b) for a,b in combinations(off,2) if b not in g[a]);aug={}
    for x,sq in zip((4,6),named):
        h=graph(v,g,sq,True);q=[a,b,*sorted(set(h)-set(g))];assert all(j not in h[i] for i,j in combinations(q,2));aug[str(x)]=dict(first=check(h,1),off_path_certificate=q)
    out=dict(named=arms,squares=allcases,parent=commit,transfer=aug);(T/'ramsey_path_square_four_port.json').write_text(json.dumps(out,indent=1)+'\n');print('squares',len(allcases),'legal',sum(c['actual_legal'] for c in allcases),'mismatches',sum(c['actual_legal']!=c['predict_legal'] for c in allcases),commit,aug)
if __name__=='__main__':run()
