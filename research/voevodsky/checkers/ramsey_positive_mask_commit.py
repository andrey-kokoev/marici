"""Fit without extension labels; holdout probes never use actual target edges for ranking."""
from math import log,comb
from itertools import combinations
from fractions import Fraction as Q
from ramsey_shared_mask_explanations import CAT,decode,firstpath,paths,measure,T,json,model,score,audit,partial,Counter

lines=(CAT/'r37_22.g6').read_text().splitlines();dest=T/'ramsey_positive_mask_commit_fit.json'
def key(d,f):return f'{d}:{f}'
def fit():
    table={}
    for r in json.loads((T/'ramsey_positive_tie_stress.json').read_text()):
        g=decode(lines[r['record']]);p=r['path'];P=sum(1<<v for v in p);out=set(range(22))-set(p)
        for vs in combinations(sorted(out),3):
            for x in out-set(vs):
                f=sum(bool(g[x]&g[v]&P) for v in vs);d=(g[x]&P).bit_count();k=sum(g[x]>>v&1 for v in vs)
                for a in [d,'*']:table.setdefault(key(a,f),[1]*(4-f))[k]+=1
    dest.write_text(json.dumps(table,indent=1)+'\n')

def test(ctx,p,g,M,legal,colors,first,group,support,ok,ct,ex,table,pressure=False,release=False):
    ct['positive']+=1;vs=[v for v,t in ctx];P=sum(1<<i for i in p);edges=[(v,w) for v,w in combinations(vs,2) if g[v]>>w&1];memo={};scores={};chosen={};counts={};actual={}
    def patterns(j,x):
        if (j,x) not in memo:
            forced=sum(1<<i for i,v in enumerate(vs) if g[v]&g[x]&P);valid={s for s in range(8) if not s&forced};f=forced.bit_count();d=(g[x]&P).bit_count();counts[x]=[table.get(key(a,f),[1]*(4-f)) for a in (d,'*')];by={m:set() for m in M[x][j]}
            for s in valid:
                es=edges+[(x,v) for i,v in enumerate(vs) if s>>i&1]
                for m in by:
                    if all(colors(x,m,j,v,t)&(1<<((s>>i)&1)) for i,(v,t) in enumerate(ctx)) and legal(ctx+((x,m),),j,es):by[m].add(s)
            memo[j,x]=valid,by,set().union(*by.values())
        return memo[j,x]
    for z in group:
        j,x=z;valid,by,hit=patterns(j,x);bh=patterns(first,x)[2];d=counts[x][0];f=3-(len(valid).bit_length()-1);m=max(sorted(support[z][0]),key=lambda m:len(by[m]));chosen[z]=m;scores[z]=[Q(len(hit),len(valid)),Q(len(hit-bh),len(valid)),sum(Q(d[s.bit_count()],sum(d)*comb(3-f,s.bit_count())) for s in hit),Q(len(by[m]),len(valid))]
    restricted={z for z in group if scores[z][3]<scores[z][0]}
    if pressure:
        ct['restricted_contexts']+=bool(restricted);ct['restricted_pairs']+=len(restricted)
        for j,x in group:
            v,_,h=memo[j,x];b=counts[x][1];scores[j,x].append(sum(Q(b[s.bit_count()],sum(b)*comb(len(v).bit_length()-1,s.bit_count())) for s in h))
    for x,(d,b) in counts.items():
        s=sum((g[x]>>v&1)<<i for i,v in enumerate(vs));actual[x]=s;k=s.bit_count();ct['sites']+=1;ct['degree_nll']-=log(d[k]/sum(d));ct['forced_nll']-=log(b[k]/sum(b))
    for z in group:assert (actual[z[1]] in memo[z][2])==ok(z)
    if pressure:
        for z in restricted:
            j,x=z;pat=actual[x];v,by,h=memo[z];ct['restricted_pair_works']+=pat in h
            if pat in h and pat not in by[chosen[z]]:
                ct['offline_wrong_mask']+=1
                if 'offline_mask' not in ex:ex['offline_mask']=dict(ctx=ctx,baseline=22+first,port=22+j,site=x,actual_pattern=pat,named=chosen[z],alternative=min(m for m in by if pat in by[m]),union=len(h),committed=len(by[chosen[z]]))
    for order,seq in [('ord',group),('rev',group[::-1])]:
        if pressure:
            a=max(seq,key=lambda z:scores[z][2]);b=max(seq,key=lambda z:scores[z][4]);ct[order+'_degree_forced_gain']+=ok(a) and not ok(b);ct[order+'_degree_forced_loss']+=ok(b) and not ok(a)
        base=max(seq,key=lambda z:scores[z][0]);ct[order+'_base']+=ok(base)
        for i,k in enumerate(['exclusive','degree','commit'],1):
            z=max(seq,key=lambda z:scores[z][i]);pair=ok(z);works=pair if i!=3 else actual[z[1]] in memo[z][1][chosen[z]];tag=order+'_'+k;ct[tag+'_changed']+=z!=base;ct[tag+'_gain']+=works and not ok(base);ct[tag+'_loss']+=ok(base) and not works;ct[tag+'_wrong_mask']+=pair and not works;ct[tag+'_pair_gain']+=pair and not ok(base)
            if pressure and i==3:
                ct[tag+'_restricted']+=z in restricted
                if release and memo[z][2]:
                    j,x=z;_,by,hit=memo[z];info={}
                    for name,pool in [('all',sorted(by)),('contrast',sorted(support[z][0]))]:
                        for bits in sorted(range(8),key=lambda v:(v.bit_count(),v)):
                            plan={a:next((m for m in pool if all(s in by[m] for s in hit if s&bits==a)),None) for a in {s&bits for s in hit}}
                            if all(m is not None for m in plan.values()):
                                if pair:assert actual[x] in by[plan[actual[x]&bits]]
                                info[name]=dict(bits=bits,plan=plan);ct[tag+'_'+name+'_reads_'+str(bits.bit_count())]+=1;break
                        else:ct[tag+'_'+name+'_impossible']+=1;info[name]=None
                    assert info['all'] is not None
                    if tuple(ctx)==((8,5),(9,2),(14,8)) and j==2 and x==18:ex[tag+'_diagnostic']=dict(ctx=ctx,port=22+j,site=x,masks={m:sorted(s) for m,s in by.items() if s},contrast_masks=sorted(support[z][0]),actual=actual[x],plans=info)
                    if pair and not works and tag+'_release_miss' not in ex:ex[tag+'_release_miss']=dict(ctx=ctx,port=22+j,site=x,actual=actual[x],plans=info)
                if pair and not works and tag+'_wrong' not in ex:
                    j,x=z;by=memo[z][1];pat=actual[x];ex[tag+'_wrong']=dict(ctx=ctx,baseline_port=22+first,port=22+j,site=x,actual_pattern=pat,named=chosen[z],alternative=min(m for m in by if pat in by[m]),reference=base)
            if not works and ok(base) and tag not in ex:ex[tag]=dict(ctx=ctx,baseline_port=22+first,nominee=z,reference=base,named_mask=chosen[z] if i==3 else None,pair_works=pair)
if __name__=='__main__':
    import sys
    if '--fit' in sys.argv:fit();sys.exit()
    release='--release' in sys.argv;pressure=release or '--pressure' in sys.argv;table=json.loads(dest.read_text());out=[];prior=json.loads(model.read_text())['veto']['order'];plans=[]
    for n in range(178 if release else 173 if pressure else 170,len(lines)):
        raw=decode(lines[n]);g={i:{j for j in range(22) if a>>j&1} for i,a in enumerate(raw)};p=firstpath(g)
        if not p:continue
        b=min((q for q in paths(g) if set(q)!=set(p)),key=lambda q:(len(set(q)&set(p)),q));plans.append((n,[p,p[::-1],list(b)]))
        if len(plans)==(4 if release else 6 if pressure else 3):break
    for n,ps in plans:
        for tag,p in zip('ARB',ps):
            if release and n==178 and tag!='R':continue
            r=measure(n,prior,preoffer=partial(score,shared=partial(audit,commit_probe=partial(test,table=table,pressure=pressure,release=release))),path_selector=lambda _:p);r['mark']=tag;out.append(r)
    (T/('ramsey_mask_release.json' if release else 'ramsey_positive_commit_pressure.json' if pressure else 'ramsey_positive_mask_commit.json')).write_text(json.dumps(out,indent=2)+'\n')
