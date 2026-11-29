"""Exact local growth labels vs frozen pre-offer scores. See ramsey_preoffer_three.md."""
from ramsey_three_growth_predictions import combinations,Counter,json,T,model,measure

def score(record,p,g,data,ext,rows,single,prior,ablate=False):
    ids=lambda vs:sum(1<<v for v in vs);pool=set(range(22))-set(p);masks={}
    for x in pool:
        start=[m for m in range(16) if all(single(x,m,rows(col,None)) for col in (4,6))];masks[x]=[sum(single(x,m,rows(4,j)) for m in start) for j in range(4)]
    ct=Counter();ex={}
    for ctx,mask in data.items():
        rivals=[j for j in prior if mask>>j&1]
        if len(rivals)<2:continue
        ct['contexts']+=1;ret={v for v,m in ctx};old=sorted(set(p)|ret);unused=sorted(pool-ret);assert len(unused)==11;scores={k:{} for k in ('six','conflict','reserve','breadth')};site={};blocked={};missed={}
        if ablate:scores.update(five={},miss={})
        for j in rivals:
            red=rows(4,j)[j]|ids(v for v,m in ctx if m>>j&1);avail=[v for v in old if v!=p[7] and not (red|g[p[7]])>>v&1];sixes=[ids(q)|1<<p[7] for q in combinations(avail,4) if all(not g[u]>>v&1 for u,v in combinations(q,2))];blocked[j]={x for x in unused if g[x]&red and any(not g[x]&s for s in sixes)};scores['six'][j]=len(sixes);scores['conflict'][j]=len(blocked[j]);site[j]=max(unused,key=lambda x:masks[x][j]);scores['reserve'][j]=-masks[site[j]][j];scores['breadth'][j]=-sum(masks[x][j]>0 for x in unused)
            if ablate:
                scores['five'][j]=sum(all(not g[u]>>v&1 for u,v in combinations(q,2)) for q in combinations(avail,3));missed[j]={x for x in unused if any(not g[x]&s for s in sixes)};scores['miss'][j]=len(missed[j]);assert blocked[j]<=missed[j]
        choices={k:min(rivals,key=s.get) for k,s in scores.items()};choices['prior']=rivals[0];grow=0;offers=ext.get(ctx,{})
        for x,bits in offers.items():
            grow|=bits
            if ablate:ct['missed_but_attach_site_slide_pairs']+=sum(bool(bits>>j&1 and x in missed[j]) for j in rivals)
            assert not any(bits>>j&1 and x in blocked[j] for j in rivals)
        for k,s in scores.items():ct[k+'_top_tie']+=sum(v==min(s.values()) for v in s.values())>1
        if not grow:continue
        ct['growable']+=1
        for k,j in choices.items():ct[k+'_dead']+=not grow>>j&1
        for k,ref in [('six','prior'),('conflict','prior'),('reserve','prior'),('conflict','six'),('reserve','breadth')]+([('six','five'),('conflict','miss')] if ablate else []):
            j,b=choices[k],choices[ref];tag=k+'_vs_'+ref;ct[tag+'_changed']+=j!=b
            if k=='reserve' and ref=='breadth' and j!=b:ct['reserve_site_failed_on_disagreements']+=not offers.get(site[j],0)>>j&1
            if (grow>>j^grow>>b)&1:
                key=tag+('_gain' if grow>>j&1 else '_loss');ct[key]+=1
                if key not in ex:ex[key]=dict(contacts=ctx,rivals=[22+i for i in rivals],scores={22+i:scores[k][i] for i in rivals},chosen=22+j,baseline=22+b,available_sites={22+i:[x for x in unused if offers.get(x,0)>>i&1] for i in rivals})
    out=dict(record=record,path=p,counts=ct,examples=ex,cold_hidden_reads={k:ct['contexts']*cost for k,cost in [('six',3),('conflict',36),('reserve',0)]});print(record,ct,flush=True);return out
if __name__=='__main__':
    import sys
    from functools import partial
    ablate='--ablate' in sys.argv;out=[];n=127 if ablate else 124;prior=json.loads(model.read_text())['veto']['order']
    for _ in range(3):
        r=measure(n,prior,preoffer=partial(score,ablate=ablate));out.append(r);n=r['record']+1
    (T/('ramsey_preoffer_ablation.json' if ablate else 'ramsey_preoffer_three.json')).write_text(json.dumps(out,indent=2)+'\n')
