"""Compare mechanisms using common hypothetical colors. Labels only for scoring."""
from functools import lru_cache,partial
from fractions import Fraction
from ramsey_mask_selector_falsification import CAT,decode,paths,firstpath,measure,T,json,model,score,Counter

def audit(n,p,g,data,ext,prior,outside,M,legal,group_audit=False,ceiling=False,tie_probe=None,commit_probe=None):
    ct=Counter();ev={k:Fraction(0) for k in (('diff','filtered','separate','same','contrast') if group_audit else ('diff','filtered'))};ex={}
    @lru_cache(None)
    def colors(x,m,j,v,t):return sum(1<<i for i,e in enumerate(([],[(x,v)])) if legal([(x,m),(v,t)],j,e))
    for ctx,mask in data.items():
        rivals=[j for j in prior if mask>>j&1];offers=ext.get(ctx,{})
        if len(rivals)<2 or not any(offers.values()):continue
        first=rivals[0]
        if any(b>>first&1 for b in offers.values()):continue
        ct['dead']+=1;pairs=[(j,x) for j in rivals[1:] for x in outside if x not in dict(ctx) and M[x][j]];val={};support={}
        for j,x in pairs:
            common=M[x][j]&M[x][first];diff=M[x][j]-common;sets=[{m for m in common if colors(x,m,j,v,t)} for v,t in ctx];same=set.intersection(*sets);contr={m:{v:colors(x,m,j,v,t)&~colors(x,m,first,v,t) for v,t in ctx} for m in same};support[j,x]={m:d for m,d in contr.items() if any(d.values())},same
            val[j,x]=dict(separate=min(map(len,sets)),same=len(same),contrast=len(support[j,x][0]),diff=len(diff),filtered=sum(all(colors(x,m,j,v,t) for v,t in ctx) for m in diff))
        ok=lambda z:bool(offers.get(z[1],0)>>z[0]&1);groups={k:[z for z in pairs if val[z][k]==maxima] for k in val[pairs[0]] for maxima in [max(v[k] for v in val.values())]};pick={k:zs[0] for k,zs in groups.items()};
        if commit_probe:
            if val[pick['contrast']]['contrast'] and len(groups['contrast'])>1:commit_probe(ctx,p,g,M,legal,colors,first,groups['contrast'],support,ok,ct,ex)
            continue
        if tie_probe:
            tie_probe(ctx,p,g,M,legal,colors,groups['contrast'],val[pick['contrast']]['contrast'],ok,ct,ex)
            continue
        if ceiling:
            for k,ref in [('same','separate'),('contrast','same'),('filtered','diff')]:
                good=[z for z in groups[k] if ok(z)];base_good=any(map(ok,groups[ref]));ct[k+'_ceiling']+=bool(good);ct[k+'_ceiling_gain']+=bool(good) and not base_good;ct[k+'_ceiling_loss']+=base_good and not good
                if ok(pick[ref]) and not ok(pick[k]):
                    reason='wrong_tie' if good else 'all_below';ct[k+'_loss_'+reason]+=1
                    if n==153 or k+'_'+reason not in ex:
                        ex.setdefault(k+'_'+reason,[]).append(dict(ctx=ctx,first=first+22,leader=pick[k],leader_score=val[pick[k]][k],group_size=len(groups[k]),good_leaders=good,control=pick[ref],control_score=val[pick[ref]][k],working_pairs=[z for z in pairs if ok(z)]))
        for k,z in pick.items():
            ct[k]+=ok(z);j,x=z;vs=[v for v,t in ctx]+[x];edges=[(a,b) for a in vs for b in vs if a<b and g[a]>>b&1];assert ok(z)==any(legal(ctx+((x,m),),j,edges) for m in M[x][j])
            if k not in ('same','contrast'):continue
            ref='separate' if k=='same' else 'same';b=pick[ref];ct[k+'_changed']+=z!=b;ct[k+'_gain']+=ok(z) and not ok(b);ct[k+'_loss']+=not ok(z) and ok(b)
            if ok(z) and not ok(b):
                d,s=support[z];allowed=s if k=='same' else {m for m,vs0 in d.items() if any(col&(1<<((g[x]>>v)&1)) for v,col in vs0.items())};justified=any(legal(ctx+((x,m),),j,edges) for m in allowed);ct[k+'_justified_gain']+=justified
                if group_audit and k=='contrast' and not justified:
                    rate=lambda name:Fraction(sum(map(ok,groups[name])),len(groups[name]));delta=rate(k)-rate(ref);sign='better' if delta>0 else 'worse' if delta<0 else 'equal';ct['unrealized_'+sign]+=1
                    if sign not in ex:ex[sign]=dict(ctx=ctx,pick=z,control=b,contrast_rate=str(rate(k)),control_rate=str(rate(ref)))
            if not ok(z) and ok(b) and k not in ex:ex[k]=dict(ctx=ctx,baseline=first+22,pick=z,control=b,scores=[val[z],val[b]])
        for k in ev:
            group=groups[k];ev[k]+=Fraction(sum(map(ok,group)),len(group))
            for a,b in [(1,1),(1,-1),(-1,1),(-1,-1)]:
                z=min(group,key=lambda z:(a*prior.index(z[0]),b*z[1]));ct[f'{k}_{a}_{b}']+=ok(z)
    return dict(record=n,path=p,counts=ct,uniform={k:str(v) for k,v in ev.items()},examples=ex)
if __name__=='__main__':
    import sys
    ceiling='--ceiling' in sys.argv;group_audit=ceiling or '--group-audit' in sys.argv;plans=[];out=[];prior=json.loads(model.read_text())['veto']['order'];lines=(CAT/'r37_22.g6').read_text().splitlines()
    for n in range(153 if ceiling else 149,len(lines)):
        if ceiling and n==154:continue
        raw=decode(lines[n]);g={i:{j for j in range(22) if a>>j&1} for i,a in enumerate(raw)};p=firstpath(g)
        if not p:continue
        b=min((q for q in paths(g) if set(q)!=set(p)),key=lambda q:(len(set(q)&set(p)),q));plans.append((n,[p,p[::-1],list(b)]))
        if len(plans)==(4 if ceiling else 6 if group_audit else 3):break
    for n,ps in plans:
        for tag,p in zip('ARB',ps):
            if ceiling and n==153 and tag!='A':continue
            r=measure(n,prior,preoffer=partial(score,shared=partial(audit,group_audit=group_audit,ceiling=ceiling)),path_selector=lambda _:p);r['mark']=tag;out.append(r)
    (T/('ramsey_shared_mask_ceiling.json' if ceiling else 'ramsey_shared_mask_group_audit.json' if group_audit else 'ramsey_shared_mask_explanations.json')).write_text(json.dumps(out,indent=2)+'\n')
