"""Index all admitted four-site extensions by their three-site restrictions."""
from collections import defaultdict,Counter
from ramsey_marked_port_prior import run,T,json,model

def measure(n,prior):
    data={};extended=defaultdict(lambda:defaultdict(list))
    def collect(p,F,ctx,label):
        if len(ctx) not in (3,4):return
        valid=sum(1<<j for j in prior if label(j));key=tuple(ctx)
        if len(ctx)==3:data[key]=valid
        else:
            for i,(x,m) in enumerate(key):extended[key[:i]+key[i+1:]][x].append((m,valid))
    r=run(n,selection=collect);ct=Counter();examples={}
    for ctx,legal in data.items():
        if legal.bit_count()<2:continue
        ct['rival_contexts']+=1;first=next(j for j in prior if legal>>j&1);sites=extended.get(ctx,{});ct['contexts_without_offer']+=not sites;anysite=0;split=False;wins=Counter()
        for x,rows in sorted(sites.items()):
            ok=0
            for m,mask in rows:
                assert not mask&~legal;ok|=mask
            anysite|=ok;ct['offers']+=1;ct['all_fail']+=not ok;ct['all_pass']+=ok==legal;ct['baseline_success']+=bool(ok>>first&1);ct['oracle_success']+=bool(ok)
            for j in prior:wins[j]+=bool(ok>>j&1)
            if ok and ok!=legal:
                ct['split_offers']+=1;split=True
                if not ok>>first&1 and 'miss' not in examples:examples['miss']=dict(contacts=ctx,legal_ports=[22+j for j in prior if legal>>j&1],first=22+first,site=x,admissible_masks=[m for m,_ in rows],survivors={22+j:[m for m,b in rows if b>>j&1] for j in prior if legal>>j&1})
        ct['contexts_with_split_offer']+=split;ct['contexts_split_any_site']+=bool(anysite and anysite!=legal);ct['first_dead_other_grows']+=bool(anysite and not anysite>>first&1)
        if anysite and anysite!=legal and 'dead' not in examples:examples['dead']=dict(contacts=ctx,legal_ports=[22+j for j in prior if legal>>j&1],offer_count=len(sites),site_counts={22+j:wins[j] for j in prior if legal>>j&1})
    assert ct['offers']==ct['all_fail']+ct['all_pass']+ct['split_offers'];row=dict(record=r['record'],path=r['path'],counts=ct,examples=examples);print(row,flush=True);return row
if __name__=='__main__':
    prior=json.loads(model.read_text())['veto']['order'];out=[];n=112
    for _ in range(3):
        r=measure(n,prior);out.append(r);n=r['record']+1
    (T/'ramsey_marked_port_one_site_growth.json').write_text(json.dumps(out,indent=2)+'\n')
