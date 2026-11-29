"""Single rival and single site nomination policies. See frozen contract."""
from ramsey_three_growth_predictions import T,json,model,measure,Counter,combinations
from ramsey_retention_slice import check,has

def score(record,p,g,data,ext,rows,single,prior,ablate=False):
    ids=lambda xs:sum(1<<x for x in xs);P=ids(p);extsites=sorted(set(range(22))-set(p));starts=[rows(c,None) for c in (4,6)];project={};ct=Counter();examples={}
    for x in extsites:
        a=[m for m in range(16) if all(single(x,m,r) for r in starts)];project[x]=[{m for m in a if single(x,m,rows(4,j))} for j in range(4)]
    def graph(ctx,r):
        old=p+[v for v,_ in ctx];O=ids(old);V=O|(15<<22);h=[0]*26
        for i in old:h[i]=g[i]&O
        for j,rj in enumerate(r):
            h[22+j]=rj|ids(x for x,m in ctx if m>>j&1)
            for i in old:
                if h[22+j]>>i&1:h[i]|=1<<(22+j)
        return h,V
    for ctx,mask in data.items():
        rivals=[j for j in prior if mask>>j&1];
        if len(rivals)<2:continue
        first,*rest=rivals;ct['contexts']+=1;ret=dict(ctx);unused=[x for x in extsites if x not in ret];pairs=[(j,x) for j in rest for x in unused if project[x][j]];offers=ext.get(ctx,{});dead=bool(any(offers.values()) and not any(m>>first&1 for m in offers.values()));ct['dead']+=dead
        def safe(r):
            h,V=graph(ctx,r);blue=[~a for a in h];return {v for v in ret if not has(blue,V&~((1<<v)|h[v]),5)}
        safe0=safe(starts[0])&safe(starts[1]);ss={};templates={}
        for j in rivals:
            r=rows(4,j);templates[j]=safe0&safe(r);red=r[j]|ids(v for v,m in ctx if m>>j&1);pool=[i for i in p+list(ret) if i!=p[7] and not (red|g[p[7]])>>i&1];ss[j]=[P&(ids(q)|1<<p[7]) for q in combinations(pool,4) if all(not g[u]>>v&1 for u,v in combinations(q,2))]
        picks={};v=None;passed={}
        if pairs:
            picks['id']=pairs[0];picks['diff']=max(pairs,key=lambda z:len(project[z[1]][z[0]]-project[z[1]][first]));picks['reserve']=max(pairs,key=lambda z:len(project[z[1]][z[0]]));picks['few']=min(pairs,key=lambda z:len(ss[z[0]]));miss=lambda j,x:sum(not g[x]&q for q in ss[j]);picks['hit']=min(pairs,key=lambda z:(miss(*z),-miss(first,z[1])))
            if ablate:picks['rival_only']=min(pairs,key=lambda z:miss(*z))
            match=next(((j,x,v) for j,x in pairs for v in sorted(templates[j]) if not (g[x]^g[v])&P and ret[v] in project[x][j]),None)
            if match:j,x,v=match;picks['copy']=(j,x)
        if v is None:
            reason='no_safe_template' if not any(templates[j] for j in rest) else 'no_compatible_site';ct['copy_'+reason]+=1;ct['dead_copy_'+reason]+=dead
        for tag,(j,x) in picks.items():
            found=None;allowed=project[x][j]
            if tag=='copy':
                matched=not g[x]>>v&1 and not (g[x]^g[v])&ids(i for i in ret if i!=v);allowed=[ret[v]] if matched else [];ct['copy_contact_mismatch']+=not matched;ct['dead_copy_contact_mismatch']+=dead and not matched
            for m in sorted(allowed):
                if all(check(*graph(ctx+((x,m),),r),3,7) for r in starts+[rows(4,j)]):found=m;break
            ok=found is not None;truth=bool(offers.get(x,0)>>j&1)
            if tag=='copy':assert ok==matched and (not ok or truth)
            else:assert ok==truth
            passed[tag]=ok
            if ablate and tag=='diff' and ok and dead:
                novel=project[x][j]-project[x][first];justified=any(all(check(*graph(ctx+((x,m),),r),3,7) for r in starts+[rows(4,j)]) for m in novel);ct['diff_rescue_has_novel_mask']+=justified;ct['diff_rescue_shared_only']+=not justified
            ct[tag+'_certified']+=ok;ct[tag+'_rescues']+=ok and dead
            key=tag+('_rescue' if ok else '_miss');
            if dead and key not in examples:examples[key]=dict(ctx=ctx,baseline=22+first,rival=22+j,site=x,certified_mask=found,actual_growing_sites=[(22+k,y) for k in rest for y,b in offers.items() if b>>k&1])
        if ablate and dead:
            for k,b in [('diff','reserve'),('hit','few'),('hit','rival_only'),('copy','id')]:
                a,z=passed.get(k,False),passed.get(b,False);ct[k+'_vs_'+b+'_gain']+=a and not z;ct[k+'_vs_'+b+'_loss']+=z and not a
            allcopies=[(j,x,t) for j,x in pairs for t in templates[j] if ret[t] in project[x][j] and not (g[x]^g[t])&P and not g[x]>>t&1 and not (g[x]^g[t])&ids(i for i in ret if i!=t)]
            assert all(offers.get(x,0)>>j&1 and all(check(*graph(ctx+((x,ret[t]),),r),3,7) for r in starts+[rows(4,j)]) for j,x,t in allcopies);ct['oracle_copy_rescuable']+=bool(allcopies)
    print(record,ct,flush=True);return dict(record=record,path=p,counts=ct,examples=examples)
if __name__=='__main__':
    import sys
    from functools import partial
    ablate='--ablate' in sys.argv;out=[];n=136 if ablate else 133;prior=json.loads(model.read_text())['veto']['order']
    for _ in range(3):
        r=measure(n,prior,preoffer=partial(score,ablate=ablate));out.append(r);n=r['record']+1
    (T/('ramsey_targeted_rescue_ablation.json' if ablate else 'ramsey_targeted_rescues.json')).write_text(json.dumps(out,indent=2)+'\n')
