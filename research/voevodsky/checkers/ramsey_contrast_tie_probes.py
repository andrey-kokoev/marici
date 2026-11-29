"""Offline replay. No actual target-to-retained colors enter choose()."""
from fractions import Fraction
from itertools import combinations
from ramsey_shared_mask_explanations import CAT,decode,firstpath,paths,measure,T,json,model,score,audit,partial,Counter

def choose(ctx,p,g,M,legal,colors,group):
    vs=[v for v,t in ctx];P=sum(1<<i for i in p);edges=[(a,b) for a,b in combinations(vs,2) if g[a]>>b&1];patterns={};possible={};votes=Counter(x for j,x in group)
    for j,x in group:
        forced=sum(1<<i for i,v in enumerate(vs) if g[x]&g[v]&P);possible[x]={s for s in range(8) if not s&forced};hit=set()
        for s in possible[x]:  # Other patterns create a triangle in the old graph.
            es=edges+[(x,v) for i,v in enumerate(vs) if s>>i&1];ms=[m for m in M[x][j] if all(colors(x,m,j,v,t) & (1<<((s>>i)&1)) for i,(v,t) in enumerate(ctx))]
            if any(legal(ctx+((x,m),),j,es) for m in ms):hit.add(s)
        patterns[j,x]=hit
    cert=[z for z in group if patterns[z]==possible[z[1]]];return dict(base=group[0],cover=max(group,key=lambda z:len(patterns[z])),cert=next(iter(cert),group[0]),votes=max(group,key=lambda z:votes[z[1]])),patterns,possible,cert

def test(ctx,p,g,M,legal,colors,group,top,ok,ct,ex,fraction=False,stress=False):
    cat='single' if len(group)==1 else ('positive' if top else 'zero');picks,hit,possible,cert=choose(ctx,p,g,M,legal,colors,group);ct[cat]+=1
    if fraction:
        picks['fraction']=max(group,key=lambda z:Fraction(len(hit[z]),len(possible[z[1]])));picks['all8']=next((z for z in group if len(hit[z])==8),group[0]);votes=Counter(x for j,x in group);ct[cat+'_votes_vary']+=len(set(votes.values()))>1;ct[cat+'_votes_changed']+=picks['votes']!=picks['base']
        for k,b in [('fraction','cover'),('cert','all8')]:
            tag=cat+'_'+k+'_vs_'+b;z=picks[k];control=picks[b];ct[tag+'_gain']+=ok(z) and not ok(control);ct[tag+'_loss']+=ok(control) and not ok(z)
            if not cert and k=='fraction':ct[tag+'_no_cert_gain']+=ok(z) and not ok(control);ct[tag+'_no_cert_loss']+=ok(control) and not ok(z)
            if ok(control) and not ok(z) and tag not in ex:ex[tag]=dict(ctx=ctx,chosen=z,control=control,coverage=[(len(hit[w]),len(possible[w[1]])) for w in (z,control)])
    if stress and cat=='positive':
        ct['pos_mixed']+=0<sum(map(ok,group))<len(group);ct['pos_cert_available']+=bool(cert);votes=Counter(x for j,x in group);vg=[z for z in group if votes[z[1]]==max(votes.values())];delta=Fraction(sum(map(ok,vg)),len(vg))-Fraction(sum(map(ok,group)),len(group));ct['pos_votes_group_'+('better' if delta>0 else 'worse' if delta<0 else 'equal')]+=1
        for name,seq in [('ord',group),('rev',group[::-1])]:
            opts=dict(base=seq[0],cover=max(seq,key=lambda z:len(hit[z])),fraction=max(seq,key=lambda z:Fraction(len(hit[z]),len(possible[z[1]]))),cert=next((z for z in seq if z in cert),seq[0]),votes=max(seq,key=lambda z:votes[z[1]]))
            for k,b in [('cover','base'),('cert','base'),('votes','base'),('fraction','cover')]:
                a,d=opts[k],opts[b];key='pos_'+name+'_'+k+'_vs_'+b;ct[key+'_changed']+=a!=d;ct[key+'_gain']+=ok(a) and not ok(d);ct[key+'_loss']+=ok(d) and not ok(a)
                if a!=d and ok(a)!=ok(d) and key not in ex:ex[key]=dict(ctx=ctx,score=top,chosen=a,control=d,chosen_ok=ok(a),coverage=[(len(hit[w]),len(possible[w[1]])) for w in (a,d)])
    for z in group:
        actual=sum(1<<i for i,(v,t) in enumerate(ctx) if g[z[1]]>>v&1);assert actual in possible[z[1]] and (actual in hit[z])==ok(z)
    assert all(ok(z) for z in cert);ct['has_certificate']+=bool(cert)
    for k,z in picks.items():
        ct[k+'_rescues']+=ok(z);b=picks['base'];ct[cat+'_'+k+'_gain']+=ok(z) and not ok(b);ct[cat+'_'+k+'_loss']+=ok(b) and not ok(z)
        if not ok(z) and ok(b) and k not in ex:ex[k]=dict(ctx=ctx,score=top,group=group,chosen=z,baseline=b,working_patterns=sorted(hit[z]),baseline_patterns=sorted(hit[b]))
    ct['cert_beats_cover']+=ok(picks['cert']) and not ok(picks['cover']);ct['cover_beats_cert']+=ok(picks['cover']) and not ok(picks['cert']);ct['cert_over_strictly_broader_failure']+=bool(cert) and not ok(picks['cover']) and len(hit[picks['cover']])>len(hit[picks['cert']])

if __name__=='__main__':
    import sys
    stress='--stress' in sys.argv;fraction=stress or '--fraction' in sys.argv;plans=[];out=[];prior=json.loads(model.read_text())['veto']['order'];lines=(CAT/'r37_22.g6').read_text().splitlines()
    for n in range(164 if stress else 161 if fraction else 158,len(lines)):
        raw=decode(lines[n]);g={i:{j for j in range(22) if a>>j&1} for i,a in enumerate(raw)};p=firstpath(g)
        if not p:continue
        b=min((q for q in paths(g) if set(q)!=set(p)),key=lambda q:(len(set(q)&set(p)),q));plans.append((n,[p,p[::-1],list(b)]))
        if len(plans)==(6 if stress else 3):break
    for n,ps in plans:
        for tag,p in zip('ARB',ps):
            r=measure(n,prior,preoffer=partial(score,shared=partial(audit,tie_probe=partial(test,fraction=fraction,stress=stress))),path_selector=lambda _:p);r['mark']=tag;out.append(r)
    (T/('ramsey_positive_tie_stress.json' if stress else 'ramsey_contrast_tie_fraction.json' if fraction else 'ramsey_contrast_tie_probes.json')).write_text(json.dumps(out,indent=2)+'\n')
