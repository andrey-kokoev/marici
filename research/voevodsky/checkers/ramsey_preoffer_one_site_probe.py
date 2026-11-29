"""Test exactly one named site, using clique checks on its induced graph only."""
from ramsey_preoffer_three import score,T,model,json,Counter,measure
from ramsey_retention_slice import check

def probe(record,p,g,data,ext,rows,single,prior):
    diagnostic=record==127
    if diagnostic:data={k:v for k,v in data.items() if k==((6,0),(11,1),(15,2))};assert len(data)==1
    result=score(record,p,g,data,ext,rows,single,prior);pool=set(range(22))-set(p);ports=list(range(22,26));ids=lambda xs:sum(1<<i for i in xs);starts=[rows(c,None) for c in (4,6)];project={}
    for x in pool:
        a=[m for m in range(16) if all(single(x,m,r) for r in starts)];project[x]=[[m for m in a if single(x,m,rows(4,j))] for j in range(4)]
    ct=Counter();examples={}
    for ctx,mask in data.items():
        rivals=[j for j in prior if mask>>j&1]
        if len(rivals)<2:continue
        unused=sorted(pool-{x for x,_ in ctx});s={x:sum(len(project[x][j]) for j in rivals) for x in unused};choices={'reserve_probe':max(unused,key=s.get),'id_probe':next((x for x in unused if s[x]),unused[0])};grow=0;offers=ext.get(ctx,{})
        for b in offers.values():grow|=b
        def witness(j,x):
            old=p+[v for v,_ in ctx]+[x];O=ids(old);V=O|ids(ports)
            for m in project[x][j]:
                for r in starts+[rows(4,j)]:
                    h=[0]*26
                    for i in old:h[i]=g[i]&O
                    for t,port in enumerate(ports):
                        h[port]=r[t]|ids(v for v,z in (*ctx,(x,m)) if z>>t&1)
                        for v in old:
                            if h[port]>>v&1:h[v]|=1<<port
                    if not check(h,V,3,7):break
                else:return m
            return None
        dead={}
        for tag,x in choices.items():
            ws={22+j:m for j in rivals if (m:=witness(j,x)) is not None};assert ids(k-22 for k in ws)==offers.get(x,0);j=next((k for k in rivals if 22+k in ws),rivals[0]);ct[tag+'_certified']+=bool(ws);dead[tag]=bool(grow and not grow>>j&1);ct[tag+'_dead']+=dead[tag];ct[tag+'_rescued']+=bool(ws and not grow>>rivals[0]&1)
            if diagnostic or (ws and not grow>>rivals[0]&1 and tag not in examples):examples[tag]=dict(ctx=ctx,site=x,masks=ws,chosen=22+j)
        ct['distinct_nominees']+=len(set(choices.values()))==2;ct['reserve_beats_id']+=dead['id_probe'] and not dead['reserve_probe'];ct['id_beats_reserve']+=dead['reserve_probe'] and not dead['id_probe']
        if diagnostic:examples['site19']={22+j:witness(j,19) for j in rivals}
    result.update(probe=ct,probe_examples=examples,cold_reads_per_probe_policy=6*result['counts']['contexts']);return result
if __name__=='__main__':
    prior=json.loads(model.read_text())['veto']['order'];out=[measure(127,prior,preoffer=probe)];n=130
    for _ in range(3):
        r=measure(n,prior,preoffer=probe);out.append(r);n=r['record']+1
    (T/'ramsey_preoffer_one_site_probe.json').write_text(json.dumps(out,indent=2)+'\n')
