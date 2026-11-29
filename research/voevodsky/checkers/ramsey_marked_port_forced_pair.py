"""Use a fixed blue five to certify an exterior red pair in an admitted start."""
from itertools import combinations
from functools import lru_cache
from ramsey_marked_port_live_sites import projector,run,orders,json,T,Counter,trials,model


def setup(p,F):
    ids=lambda s:sum(1<<x for x in s);ports=list(range(22,26));vs=p+ports;fives={}
    for col in (4,6):
        nbr={x:set(F[x]) for x in p}
        for j,row in zip(ports,[(1,5,8),(2,5,8),(1,col,8),(2,col,8)]):
            nbr[j]={p[i-1] for i in row}
            for x in nbr[j]:nbr[x].add(j)
        for q in combinations(vs,5):
            if all(b not in nbr[a] for a,b in combinations(q,2)):fives.setdefault(ids(q),(col,q))
    @lru_cache(None)
    def pair(x,m,y,n):
        hit=ids(F[x]|F[y])|((m|n)<<22)
        return next((w for mask,w in fives.items() if not hit&mask),None)
    ext=set(range(len(F)))-set(p);tables=[]
    for a,b in [(1,5),(2,5),(1,4),(2,4)]:
        free=sorted(set(p)-{p[a-1],p[b-1],p[6],p[7]});tab={}
        for k in range(6):
            for q in combinations(free,k):
                path=(p[7],)+q
                if any(y in F[x] for x,y in combinations(path,2)):continue
                xs=sorted(x for x in ext if F[x].isdisjoint(path))
                for s in combinations(xs,5-k):tab.setdefault(s,path)
        tables.append(tab)
    @lru_cache(None)
    def active(j,blue):return [(s,q) for s,q in tables[j].items() if all(blue>>x&1 for x in s)]
    return pair,active


def measure(n,prior):
    tools=None;ct=Counter();example={}
    def observe(p,F,ctx,label):
        nonlocal tools,example
        if tools is None:tools=(*setup(p,F),projector(p,F))
        pair,active,project=tools;_,v,_=orders(p,F,ctx);m=dict(ctx);blue=[sum(1<<x for x,t in ctx if not(t>>j&1)) for j in range(4)];old=[not v[j] and not project(j,blue[j])[1] for j in range(4)];new=old.copy();proof={}
        if not any(old):
            ct['without_old']+=1
            for j in prior:
                if v[j]:continue
                obligations=active(j,blue[j]);assert obligations
                cert=[]
                for s,path in obligations:
                    w=next(((x,y,pair(x,m[x],y,m[y])) for x,y in combinations(s,2) if pair(x,m[x],y,m[y])),None)
                    if w is None:break
                    cert.append(dict(candidate=path+s+(22+j,),forced_pair=w[:2],start_five=w[2]))
                else:new[j]=True;proof[j]=cert
        ranks=[sorted(prior,key=lambda j:(v[j],not cs[j])) for cs in (old,new)];y=[label(j) for j in range(4)];assert all(not new[j] or y[j] for j in prior);a,b=[trials(o,y) for o in ranks];assert b<=a;ct['contexts']+=1;ct['baseline_trials']+=a;ct['new_trials']+=b;ct['new_contexts']+=bool(proof);ct['improved']+=b<a;ct['changed_first']+=ranks[0][0]!=ranks[1][0];ct['extra_first_success']+=int(y[ranks[1][0]])-int(y[ranks[0][0]])
        if b<a and (not example or len(proof[ranks[1][0]])<len(example['proof'])):example=dict(ctx=ctx,old_port=22+ranks[0][0],new_port=22+ranks[1][0],proof=proof[ranks[1][0]],actual_legal=y,baseline_trials=a)
    row=run(n,selection=observe);out=dict(record=row['record'],path=row['path'],counts=ct,example=example,ranking_hidden_reads=0);print(out,flush=True);return out
if __name__=='__main__':
    prior=json.loads(model.read_text())['veto']['order'];n=109;out=[]
    for _ in range(3):
        r=measure(n,prior);out.append(r);n=r['record']+1
    (T/'ramsey_marked_port_forced_pair.json').write_text(json.dumps(out,indent=2)+'\n')
