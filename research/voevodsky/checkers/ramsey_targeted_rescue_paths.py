"""Within-parent rescue stress test. Path choice sees parent adjacency only."""
from functools import partial
from ramsey_growth_path_controls import CAT,decode,firstpath,paths
from ramsey_targeted_rescues import score,T,model,json,measure

def main():
    lines=(CAT/'r37_22.g6').read_text().splitlines();plans=[];prior=json.loads(model.read_text())['veto']['order'];old={r['record']:r for r in json.loads((T/'ramsey_targeted_rescue_ablation.json').read_text())}
    for n in range(137,len(lines)):
        raw=decode(lines[n]);g={i:{j for j in range(22) if a>>j&1} for i,a in enumerate(raw)};p=firstpath(g)
        if not p:continue
        s=set(p);b=min((q for q in paths(g) if set(q)!=s),key=lambda q:(len(s.intersection(q)),q));plans.append((n,{'A':p,'R':p[::-1],'B':list(b)}))
        if len(plans)==3:break
    assert [n for n,_ in plans][:2]==[137,138] and len(plans)==3;out=[]
    for n,plan in plans:
        for tag,p in plan.items():
            r=measure(n,prior,preoffer=partial(score,ablate=True),path_selector=lambda _:p);assert r['record']==n and r['path']==p
            if tag=='A' and n in old:assert r['counts']==old[n]['counts'] and p==old[n]['path']
            r.update(mark=tag,overlap=len(set(plan['A']).intersection(p)));out.append(r)
    (T/'ramsey_targeted_rescue_paths.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
