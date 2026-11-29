"""Project possible post-slide blue sevens to their participating exterior sites."""
from itertools import combinations
from functools import lru_cache
from ramsey_marked_port_prior import run,orders,json,T,Counter,trials,model

def projector(p,F):
    ids=lambda vs:sum(1<<x for x in vs)
    ext=set(range(len(F)))-set(p);tables=[]
    for a,b in [(1,5),(2,5),(1,4),(2,4)]:
        free=set(p)-{p[a-1],p[b-1],p[6],p[7]};terms=set()
        for k in range(6):
            for q in combinations(sorted(free),k):
                path=(p[7],)+q
                if any(y in F[x] for x,y in combinations(path,2)):continue
                terms.add((5-k,ids(x for x in ext if F[x].isdisjoint(path))))
        tables.append(terms)
    @lru_cache(None)
    def project(j,blue):
        live=0;exists=False
        for need,mask in tables[j]:
            eligible=mask&blue
            if eligible.bit_count()>=need:
                exists=True
                if need:live|=eligible
        return live.bit_count(),exists
    return project

def measure(n,prior):
    lookup=None;tot=Counter();first=Counter();counts=Counter();examples={}
    def test(p,F,ctx,label):
        nonlocal lookup
        if lookup is None:lookup=projector(p,F)
        _,v,s=orders(p,F,ctx);live,exists=zip(*(lookup(j,sum(1<<x for x,m in ctx if not (m>>j&1))) for j in range(4)));assert all(x<=y for x,y in zip(live,s));scores={'prior':[0]*4,'raw':s,'binary':exists,'live':live};ranks={k:sorted(prior,key=lambda j:(v[j],score[j])) for k,score in scores.items()};y=[label(j) for j in range(4)];assert all(y[j] or v[j] or exists[j] for j in prior);ts={k:trials(o,y) for k,o in ranks.items()};counts['contexts']+=1
        for k,t in ts.items():tot[k]+=t;first[k]+=y[ranks[k][0]]
        for ref in ('prior','raw','binary'):
            sign='better' if ts['live']<ts[ref] else 'worse' if ts['live']>ts[ref] else 'tie';counts[ref+'_'+sign]+=1
            if ref=='binary' and sign!='tie' and sign not in examples:examples[sign]=dict(contacts=ctx,veto=v,raw=s,live=live,exists=exists,legal=y,ranks=ranks)
    r=run(n,selection=test);row=dict(record=r['record'],path=r['path'],trials=tot,first_legal=first,counts=counts,examples=examples,ranking_hidden_reads=0);print(row['record'],tot,counts,flush=True);return row
if __name__=='__main__':
    prior=json.loads(model.read_text())['veto']['order'];rows=[];n=103
    for _ in range(6):
        r=measure(n,prior);rows.append(r);n=r['record']+1
    (T/'ramsey_marked_port_live_sites.json').write_text(json.dumps(rows,indent=2)+'\n')
