"""Rank target/read pairs using start domains only. Diagnose the bridge after nomination."""
from itertools import combinations
from functools import partial
from ramsey_switch_motif_transfer import measure,audit,model,json,T,check

def candidates(domains):
    out=[]
    for x,D in domains.items():
        for i,j in combinations(range(3),2):
            groups={k:[s for s in D if (s>>i&1)+2*(s>>j&1)==k] for k in range(4)};absent=[k for k,ss in groups.items() if not ss]
            if len(absent)==1:out.append((len(D),x,i,j,absent[0],groups))
    return sorted(out,key=lambda t:t[:4])

def evaluate(ctx,p,g,js,hs,V,vertices,scans,ct,ex):
    vs=[v for v,m in ctx];cs=candidates({x:data[0] for x,data in scans.items()});ct['nominated']+=bool(cs);viable=set();lex=(min(scans),0,1)
    for x,(D,A,ps) in scans.items():
        reads=[]
        for i in range(3):
            sides=[[A[s] for s in D if s>>i&1==c] for c in (0,1)];top=[set.intersection(*q) if q else set() for q in sides]
            if all(top) and not ({j for j,m in top[0]}&{j for j,m in top[1]}):reads.append(i)
        viable.update((x,i,j) for i,j in combinations(reads,2))
    ct['lex_both_switch']+=lex in viable;ct['any_both_switch']+=bool(viable);ct['all_both_pairs']+=len(viable);any_bridge=False;any_cert=False
    for idx,(_,x,i,j,missing,G) in enumerate(cs):
        D,A,ps=scans[x];mid=missing^3;ends=[mid^1,mid^2];stable=lambda k:set.intersection(*(A[s] for s in G[k]));a,b=map(stable,ends);m=stable(mid);opposed=bool(a and b and not ({k for k,_ in a}&{k for k,_ in b}));key=lambda z:(js.index(z[0]-22),z[1]);names=[min(z,key=key) for z in (a,b)] if opposed else [];cert=opposed and all(z in m for z in names);alternative=opposed and bool(a&m and b&m);win=(x,i,j) in viable;assert not alternative or win;any_cert|=cert;any_bridge|=win;ct['bridge_candidates']+=1;ct['candidate_both_switch']+=win
        if idx==0:
            ct['nom_opposed']+=opposed;ct['nom_both_switch']+=win;ct['nom_named_certificate']+=cert;ct['nom_any_certificate']+=alternative
        if cert and (idx==0 or 'first_missed_by_order' not in ex):
            # Direct graph replay without the precomputed action tables.
            for s in range(128):
                nbr=(sum(1<<v for v in p)&g[x])|sum(1<<v for k,v in enumerate(vs+list(range(22,26))) if s>>k&1)
                for h,z in zip(hs,ps):
                    hh=h[:];hh[x]=nbr
                    for v in vertices:
                        if nbr>>v&1:hh[v]|=1<<x
                    assert check(hh,V|1<<x,3,7)==bool(z>>s&1)
            ex.setdefault('nominated' if idx==0 else 'first_missed_by_order',dict(ctx=ctx,target=x,reads=[vs[i],vs[j]],candidate_rank=idx+1,missing=missing,mid=mid,groups=G,ends=ends,actions=names,branch_actions={s:sorted(A[s]) for s in D}))
    for x,i,j in sorted(viable-{(x,i,j) for _,x,i,j,_,_ in cs}):
        D,A,_=scans[x];ex.setdefault('non_bridge',dict(ctx=ctx,target=x,reads=[vs[i],vs[j]],projection=sorted({(s>>i&1)+2*(s>>j&1) for s in D}),domain=D,actions={s:sorted(A[s]) for s in D}))
    ct['any_bridge_switch']+=any_bridge;ct['any_named_bridge_certificate']+=any_cert
if __name__=='__main__':
    prior=json.loads(model.read_text())['veto']['order'];out=[];n=185
    for _ in range(3):
        r=measure(n,prior,preoffer=partial(audit,bridge=True));out.append(r);n=r['record']+1
    (T/'ramsey_three_pattern_bridge.json').write_text(json.dumps(out,indent=2)+'\n')
