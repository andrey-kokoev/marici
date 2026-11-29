"""Test an old-clause pivot before consulting the action tables."""
from itertools import combinations
from ramsey_three_growth_predictions import measure,model,json,T,CAT,decode,Counter
from ramsey_retention_slice import check

def audit(n,p,g,data,ext,rows,single,prior,diagnose=False,bridge=False):
    ids=lambda vs:sum(1<<v for v in vs);P=ids(p);U=(1<<128)-1;B=[sum(1<<s for s in range(128) if s>>i&1) for i in range(7)];cols=[(U//255)<<s for s in range(8)];ct=Counter();ex={}
    triples=[(ctx,mask) for ctx,mask in sorted(data.items()) if mask.bit_count()>=2];triples=[r for r in triples if r[0]==((4,1),(6,2),(7,12))] if n==112 else triples[:80]
    for ctx,mask in triples:
        ct['contexts']+=1;js=[j for j in prior if mask>>j&1];vs=[v for v,m in ctx];old=p+vs;xs=sorted(set(range(22))-set(old));ports=list(range(22,26));vertices=old+ports;O=ids(old);V=ids(vertices);hs=[];rules=[]
        for r in [rows(4,None),rows(6,None)]+[rows(4,j) for j in js]:
            h=[0]*26
            for v in old:h[v]=g[v]&O
            for j in range(4):
                h[22+j]=r[j]|ids(v for v,m in ctx if m>>j&1)
                for v in old:
                    if h[22+j]>>v&1:h[v]|=1<<(22+j)
            def independent(q,avail):
                if len(q)==6:yield q;return
                while avail.bit_count()>=6-len(q):
                    b=avail&-avail;avail-=b;v=b.bit_length()-1;yield from independent(q+(v,),avail&~h[v])
            hs.append(h);rules.append(([(u,v) for u,v in combinations(vertices,2) if h[u]>>v&1],list(independent((),V))))
        oldedges=[e for e in rules[0][0] if max(e)<22];old6=[q for q in rules[0][1] if max(q)<22];motifs={}
        for x in xs:
            clauses={tuple(sorted(set(q)&set(vs))) for q in old6 if not ids(q)&P&g[x] and len(set(q)&set(vs))==2}
            for v in vs:motifs[x,v]=sorted((u,w) for u in vs for w in vs if u!=w and (min(u,v),max(u,v)) in clauses and g[v]>>w&1)
        nominee=max(motifs,key=lambda z:len(motifs[z]));nominee=nominee if motifs[nominee] else None;ct['nominated']+=nominee is not None;anywin=False
        scans={}
        for x in xs:
            red={v:U if g[x]>>v&1 else 0 for v in p};red.update(zip(vs+ports,B))
            def profiles(rule):
                z=U
                for a,b in rule[0]:z&=~(red[a]&red[b])
                for q in rule[1]:
                    t=0
                    for v in q:t|=red[v]
                    z&=t
                return z
            bounds=profiles((oldedges,old6));ps=list(map(profiles,rules));start=ps[0]&ps[1];acts={s:{(j+22,m) for j,z in zip(js,ps[2:]) for m in range(16) if (start&z)>>(s+8*m)&1} for s in range(8)}
            if bridge:
                scans[x]=([s for s in range(8) if start&cols[s]],acts,ps);continue
            def branches(i,bound):
                groups=[[acts[s] for s in range(8) if s>>i&1==k and bound&cols[s]] for k in (0,1)];return [set.intersection(*q) if q else set() for q in groups]
            def split(l):return all(l) and not ({j for j,m in l[0]}&{j for j,m in l[1]})
            for i,v in enumerate(vs):
                full=branches(i,start);win=bool(split(full));anywin|=win;ct['lex_switch']+=win and (x,v)==(xs[0],vs[0]);ct['all_switch_pairs']+=win
                if win and diagnose:
                    common=set.intersection(*({j for j,m in acts[s]} for s in range(8) if start&cols[s]));ct['full_read_fixed_port']+=bool(common);ex.setdefault('switch_traces',[]).append(dict(ctx=ctx,site=x,link=v,common_ports=sorted(common),actions={s:sorted(acts[s]) for s in range(8) if start&cols[s]}))
                if win:
                    ct['true_pairs_with_motif']+=bool(motifs[x,v]);ct['true_pairs_certifiable_if_named']+=bool(split(branches(i,bounds)));ct['true_pairs_at_positive_top_score']+=bool(nominee and len(motifs[x,v])==len(motifs[nominee]))
                if (x,v)!=nominee and not(n==112 and (x,v)==(12,7)):continue
                reduced=branches(i,bounds);cert=bool(split(reduced));assert not cert or win
                if (x,v)==nominee:
                    ct['both_actions']+=all(reduced);ct['certified']+=cert;ct['nominee_true']+=win
                if cert or win or n==112:
                    # Validate independently using direct graph checks on all patterns and masks.
                    for s in range(128):
                        nbr=(P&g[x])|ids(vv for k,vv in enumerate(vs+ports) if s>>k&1)
                        for h,z in zip(hs,ps):
                            hh=h[:];hh[x]=nbr
                            for vv in vertices:
                                if nbr>>vv&1:hh[vv]|=1<<x
                            assert check(hh,V|1<<x,3,7)==bool(z>>s&1)
                    key='cert' if cert else 'oracle_only' if win else 'other';ex.setdefault(str((x,v)) if n==112 else key,dict(ctx=ctx,x=x,v=v,nominee=nominee,motifs=motifs[x,v],old_domain=[s for s in range(8) if bounds&cols[s]],true_domain=[s for s in range(8) if start&cols[s]],reduced=[sorted(q) for q in reduced],exact=[sorted(q) for q in full]))
        if bridge:
            from ramsey_three_pattern_bridge import evaluate
            evaluate(ctx,p,g,js,hs,V,vertices,scans,ct,ex);continue
        ct['oracle_contexts']+=anywin
    row=dict(record=n,path=p,counts=ct,examples=ex);print(n,ct,ex,flush=True);return row
if __name__=='__main__':
    import sys
    from functools import partial
    diag='--diagnose' in sys.argv;prior=json.loads(model.read_text())['veto']['order'];out=[] if diag else [measure(112,prior,preoffer=audit)];n=182
    for _ in range(3):out.append(measure(n,prior,preoffer=partial(audit,diagnose=diag)));n=out[-1]['record']+1
    (T/('ramsey_switch_mask_intersections.json' if diag else 'ramsey_switch_motif_transfer.json')).write_text(json.dumps(out,indent=2)+'\n')
