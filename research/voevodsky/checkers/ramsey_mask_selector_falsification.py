"""Frozen pre-probe mask rules. Ranking sees path footprints and projected colors only."""
from functools import lru_cache
from ramsey_growth_path_controls import CAT,decode,paths,firstpath
from ramsey_three_growth_predictions import measure,Counter,T,json,model
from ramsey_retention_slice import check

def score(record,p,g,data,ext,rows,single,prior,ties=False,census=False,shared=None):
    P=sum(1<<i for i in p);outside=sorted(set(range(22))-set(p));foot={x:g[x]&P for x in outside};starts=[rows(c,None) for c in (4,6)];M={}
    for x in outside:
        a=[m for m in range(16) if all(single(x,m,r) for r in starts)];M[x]=[{m for m in a if single(x,m,rows(4,j))} for j in range(4)]
    def legal(z,j,edges):
        V=P|sum(1<<i for i,m in z)|(15<<22)
        for r in starts+[rows(4,j)]:
            h=[0]*26
            for i in p:h[i]=g[i]&P
            for x,m in z:
                h[x]=foot[x]
                for i in p:
                    if foot[x]>>i&1:h[i]|=1<<x
            for x,y in edges:h[x]|=1<<y;h[y]|=1<<x
            for k in range(4):
                a=r[k]|sum(1<<x for x,m in z if m>>k&1);h[22+k]=a
                for i in range(22):
                    if a>>i&1:h[i]|=1<<(22+k)
            if not check(h,V,3,7):return False
        return True
    @lru_cache(None)
    def survives(x,m,j,v,t):return any(legal([(x,m),(v,t)],j,e) for e in ([],[(x,v)]))
    if shared:return shared(record,p,g,data,ext,prior,outside,M,legal)
    ct=Counter();ex={}
    for ctx,mask in data.items():
        rivals=[j for j in prior if mask>>j&1];offers=ext.get(ctx,{})
        if census:
            unused0=set(outside)-dict(ctx).keys();pos=sum(((foot[x]>>p[6])&1)-((foot[x]>>p[7])&1) for x in unused0)>0
            for group,applies in [('admitted',True),('contestable',len(rivals)>=2),('growable',len(rivals)>=2 and any(offers.values()))]:
                if applies:ct[group+'_n']+=1;ct[group+'_positive']+=pos
        if len(rivals)<2:continue
        ct['contexts']+=1;first=rivals[0]
        if not any(offers.values()) or any(b>>first&1 for b in offers.values()):continue
        ct['dead']+=1;unused=[x for x in outside if x not in dict(ctx)];pairs=[(j,x) for j in rivals[1:] for x in unused if M[x][j]];assert pairs
        def metrics(j,x):
            R,B=M[x][j],M[x][first];novel=R-B;return len(novel),len(R),sum(all(survives(x,m,j,v,t) for v,t in ctx) for m in novel),len(R)-len(B)
        vals={z:metrics(*z) for z in pairs};names=['diff','total','filter','signed'];pick={k:max(pairs,key=lambda z:vals[z][i]) for i,k in enumerate(names)};surplus=sum(((foot[x]>>p[6])&1)-((foot[x]>>p[7])&1) for x in unused);pick['switch']=pick['diff' if surplus>0 else 'total'];truth={}
        if ties:
            ct['positive_surplus']+=surplus>0;ct['branches_differ']+=pick['diff']!=pick['total'];pick['lex']=max(pairs,key=lambda z:(vals[z][2],vals[z][0]));rev=sorted(pairs,key=lambda z:(prior.index(z[0]),-z[1]))
            for i,k in enumerate(names):pick[k+'_rev']=max(rev,key=lambda z:vals[z][i])
            pick['switch_rev']=pick[('diff' if surplus>0 else 'total')+'_rev'];pick['lex_rev']=max(rev,key=lambda z:(vals[z][2],vals[z][0]))
        for j,x in set(pick.values()):
            vs=[v for v,t in ctx]+[x];edges=[(a,b) for a in vs for b in vs if a<b and g[a]>>b&1];truth[j,x]=any(legal(ctx+((x,m),),j,edges) for m in M[x][j]);assert truth[j,x]==bool(offers.get(x,0)>>j&1)
        if census:
            ct['dead_positive']+=surplus>0
            if truth[pick['filter']] and not truth[pick['diff']]:
                j,x=pick['filter'];z=ctx+((x,0),);vs=[v for v,_ in z];edges=[(a,b) for a in vs for b in vs if a<b and g[a]>>b&1];ct['filter_gain_novel_works']+=any(legal(ctx+((x,m),),j,edges) for m in M[x][j]-M[x][first])
            if truth[pick['diff']] and not truth[pick['signed']]:ct['signed_loss_empty_baseline']+=not M[pick['signed'][1]][first]
        for k,z in pick.items():ct[k]+=truth[z]
        comps=[(k,r) for k in ('switch','filter','signed') for r in ('diff','total')]
        if ties:comps+=[(k+'_rev',r+'_rev') for k,r in comps]+[(k+s,r+s) for k,r in [('lex','filter'),('lex','diff')] for s in ('','_rev')]+[(k+'_rev',k) for k in names+['switch','lex']]
        for k,ref in comps:
                if pick[k]==pick[ref]:continue
                key=k+'_vs_'+ref;ct[key+'_changed']+=1;a,b=truth[pick[k]],truth[pick[ref]];ct[key+'_gain']+=a and not b;ct[key+'_loss']+=b and not a
                if b and not a and key not in ex:ex[key]=dict(ctx=ctx,baseline=22+first,surplus=surplus,nomination=pick[k],control=pick[ref],scores={str(z):vals[z] for z in (pick[k],pick[ref])})
    out=dict(record=record,path=p,counts=ct,examples=ex);print(record,[ct[k] for k in ['dead','diff','total','switch','filter','signed']],flush=True);return out
if __name__=='__main__':
    import sys
    from functools import partial
    ties='--ties' in sys.argv;census='--census' in sys.argv
    lines=(CAT/'r37_22.g6').read_text().splitlines();plans=[];prior=json.loads(model.read_text())['veto']['order'];out=[]
    for n in range(143 if ties or census else 140,len(lines)):
        raw=decode(lines[n]);g={i:{j for j in range(22) if a>>j&1} for i,a in enumerate(raw)};p=firstpath(g)
        if not p:continue
        b=min((q for q in paths(g) if set(q)!=set(p)),key=lambda q:(len(set(q)&set(p)),q));plans.append((n,[p,p[::-1],list(b)]))
        if len(plans)==(6 if census else 3):break
    for n,ps in plans:
        for tag,p in zip('ARB',ps):
            r=measure(n,prior,preoffer=partial(score,ties=ties,census=census),path_selector=lambda _:p);r['mark']=tag;out.append(r)
    (T/('ramsey_mask_selector_population.json' if census else 'ramsey_mask_selector_ties.json' if ties else 'ramsey_mask_selector_falsification.json')).write_text(json.dumps(out,indent=2)+'\n')
