"""Exact rival oracle. Derive two saturated incidence totals from the core, not from a supplied family. For each degree class, if 8*max row use equals its demand, discard nonsaturating rows. Each remaining row meets exactly one demand-one site."""
from ramsey_coverage_alone import D,json,model
from itertools import combinations
from collections import Counter

def prepare(c):
    g=c['core'];allrows,miss,adj=model(g);dem=[8-v.bit_count() for v in g];rs=allrows[:];stages=[]
    for d in sorted(set(dem),reverse=True):
        mask=sum(1<<i for i,k in enumerate(dem) if k==d);mx=max((r&mask).bit_count() for r in rs);total=mask.bit_count()*d
        if mx*8==total:rs=[r for r in rs if (r&mask).bit_count()==mx]
        stages.append(dict(demand=d,sites=mask.bit_count(),maximum=mx,total=total,left=len(rs)))
    M=dict(zip(allrows,miss));target=set(c['coverage']['families'][0]['rows']);singles=[i for i,d in enumerate(dem) if d==1];assert len(singles)==8 and all(sum(r>>i&1 for i in singles)==1 for r in rs);groups=[[r for r in rs if r>>i&1] for i in singles];return allrows,dem,stages,M,target,groups

def solve(data,ds,limit=1):
    allrows,dem,stages,M,target,groups=data;selected=sum(1<<i for i in ds);out=[];nodes=0
    def rec(gs,needs,rr):
        nonlocal nodes;nodes+=1
        if not gs:
            assert not any(needs)
            if set(rr)!=target:out.append(rr)
            return
        if any(not gr for gr in gs):return
        t=min(range(len(gs)),key=lambda i:len(gs[i]));rest=gs[:t]+gs[t+1:];k=len(rest);must=sum(1<<i for i,n in enumerate(needs) if n==k+1);ban=sum(1<<i for i,n in enumerate(needs) if not n)
        for r in gs[t]:
            if r&ban or r&must!=must:continue
            ns=[n-(r>>i&1) for i,n in enumerate(needs)];b=sum(1<<i for i,n in enumerate(ns) if not n);req=sum(1<<i for i,n in enumerate(ns) if n==k);m=M[r]&selected
            new=[[s for s in gr if s&req==req and not s&b and not M[s]&m] for gr in rest];rec(new,ns,rr+[r]);
            if limit and len(out)>=limit:return
    rec(groups,dem,[]);return out,nodes

def violation(M,rr):
    once=bad=0
    for r in rr:bad|=M[r]&once;once|=M[r]
    return bad

if __name__=='__main__':
    T=D.parent;old=json.loads((T/'ramsey_two_trade_cover.json').read_text());src=json.loads((T/'ramsey_degree_exact_families.json').read_text());results=[]
    for c,prior in zip([c for c in src if c['completes']],old):
        data=prepare(c);rows,_,st,M,real,groups=data;ds=[rows.index(q) for q in prior['demand_list']];rr,n=solve(data,ds);print(c['record'],st,list(map(len,groups)),len(rr),n,flush=True);results.append(dict(record=c['record'],stages=st,group_sizes=list(map(len,groups)),six_demands=prior['demand_list'],six_demand_rival=rr,nodes=n));
    (T/'ramsey_saturated_degree_oracle.json').write_text(json.dumps(results,indent=1)+'\n')
