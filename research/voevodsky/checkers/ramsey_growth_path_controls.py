"""Path controls selected from catalogue adjacency only, before scoring any slides."""
from ramsey_three_growth_predictions import T,CAT,json,model,decode,measure
from ramsey_slide_hidden_link_queries import firstpath

def paths(g,v=()):
    if len(v)==8:
        yield v;return
    for x in sorted(g if not v else g[v[-1]]):
        if x not in v and g[x].isdisjoint(v[:-1]):yield from paths(g,v+(x,))

def main():
    lines=(CAT/'r37_22.g6').read_text().splitlines();plans=[];prior=json.loads(model.read_text())['veto']['order']
    for n in range(121,len(lines)):
        raw=decode(lines[n]);g={i:{j for j in range(22) if a>>j&1} for i,a in enumerate(raw)};p=firstpath(g)
        if not p:continue
        s=set(p);b=min((q for q in paths(g) if set(q)!=s),key=lambda q:(len(s.intersection(q)),q));plans.append((n,{'A':p,'R':p[::-1],'B':list(b)}))
        if len(plans)==3:break
    assert len(plans)==3;out=[]
    for n,plan in plans:
        for tag,p in plan.items():
            r=measure(n,prior,True,path_selector=lambda g:p);assert r['record']==n and r['path']==p;r['mark']=tag;r['overlap']=len(set(plan['A']).intersection(p));out.append(r)
    (T/'ramsey_growth_path_controls.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
