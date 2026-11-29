"""Look for a switch of rivals that cannot be reduced to a switch of masks."""
from itertools import combinations
from ramsey_three_growth_predictions import measure,model,json,T
from ramsey_retention_slice import check

def search(n,p,g,data,ext,rows,single,prior):
    P=sum(1<<v for v in p);outside=set(range(22))-set(p);starts=[rows(c,None) for c in (4,6)];N=0
    # Enumerate 128 profiles together: low three bits = target links; upper four = port mask.
    U=(1<<128)-1;B=[sum(1<<i for i in range(128) if i>>k&1) for k in range(7)]
    for ctx,pm in sorted(data.items()):
        js=[j for j in prior if pm>>j&1]
        if len(js)<2:continue
        vs=[v for v,_ in ctx];vx=p+vs+list(range(22,26));O=P|sum(1<<v for v in vs);V=O|(15<<22);hs=[];constraints=[]
        for r in starts+[rows(4,j) for j in js]:
            h=[0]*26
            for v in p+vs:h[v]=g[v]&O
            for t,pr in enumerate(r):
                h[22+t]=pr|sum(1<<v for v,m in ctx if m>>t&1)
                for v in p+vs:
                    if h[22+t]>>v&1:h[v]|=1<<(22+t)
            assert check(h,V,3,7);hs.append(h);edges=[(v,w) for v,w in combinations(vx,2) if h[v]>>w&1];sixes=[]
            def ind(prefix,avail):
                if len(prefix)==6:sixes.append(prefix);return
                while avail.bit_count()>=6-len(prefix):
                    b=avail&-avail;avail-=b;v=b.bit_length()-1;ind(prefix+(v,),avail&~h[v])
            ind((),V);constraints.append((edges,sixes))
        for x in sorted(outside-set(vs)):
            N+=1;red={v:U if g[x]>>v&1 else 0 for v in p};red.update(zip(vs+list(range(22,26)),B));profiles=[]
            for edges,sixes in constraints:
                good=U
                for v,w in edges:good&=~(red[v]&red[w])
                for q in sixes:
                    hit=0
                    for v in q:hit|=red[v]
                    good&=hit
                profiles.append(good)
            start=profiles[0]&profiles[1];domain=[s for s in range(8) if start&((U//255)<<s)];actions={s:{(22+j,m) for j,prof in zip(js,profiles[2:]) for m in range(16) if (start&prof)>>((m<<3)+s)&1} for s in domain}
            if len(domain)<2 or not all(actions.values()):continue
            for i,v in enumerate(vs):
                subs=[[s for s in domain if (s>>i&1)==c] for c in (0,1)]
                if not all(subs):continue
                branch=[set.intersection(*(actions[s] for s in sub)) for sub in subs]
                if not all(branch) or {j for j,m in branch[0]}&{j for j,m in branch[1]}:continue
                # Independent replay: direct clique tests for every pattern and mask in every graph.
                for s in range(8):
                    for m in range(16):
                        nbr=(g[x]&P)|sum(1<<w for k,w in enumerate(vs) if s>>k&1)|(m<<22);truth=[]
                        for h,prof in zip(hs,profiles):
                            a=h[:];a[x]=nbr
                            for w in vx:
                                if nbr>>w&1:a[w]|=1<<x
                            y=check(a,V|1<<x,3,7);assert y==bool(prof>>((m<<3)+s)&1);truth.append(y)
                return dict(record=n,path=p,ctx=ctx,target=x,read=v,actual=sum((g[x]>>w&1)<<k for k,w in enumerate(vs)),tested=N,legal_ports=[22+j for j in js],domain=domain,actions={s:sorted(a) for s,a in actions.items()},branches=[sorted(a) for a in branch],fixed_even_with_full_read=sorted(set.intersection(*({j for j,m in a} for a in actions.values()))))
    return dict(record=n,tested=N)
if __name__=='__main__':
    prior=json.loads(model.read_text())['veto']['order'];n=112
    for _ in range(4):
        r=measure(n,prior,preoffer=search);print(r,flush=True);n=r['record']+1
        if 'branches' in r:break
    (T/'ramsey_one_read_switch_witness.json').write_text(json.dumps(r,indent=2)+'\n')
