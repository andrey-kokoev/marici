"""See contracts/ramsey_marked_port_order.md. Ranking never sees oracle labels."""
from ramsey_slide_hidden_link_queries import run,T,json,Counter

def orders(p,F,ctx):
    veto=[any(m>>j&1 and p[6] in F[x] for x,m in ctx) for j in range(4)]
    exposed=[sum(not(m>>j&1) and p[7] not in F[x] for x,m in ctx) for j in range(4)]
    fixed=list(range(4));tri=sorted(fixed,key=lambda j:veto[j]);rank=sorted(fixed,key=lambda j:(veto[j],exposed[j],j));return (fixed,tri,rank),veto,exposed

def measure(n):
    ct=Counter();stats={k:Counter() for k in ('fixed','triangle','ranked')};ex={}
    def test(p,F,ctx,label):
        seq,veto,scores=orders(p,F,ctx);ys=[label(j) for j in range(4)];assert all(not v or not y for v,y in zip(veto,ys));ct['contexts']+=1;ct['none_legal']+=not any(ys);tr=[]
        for (k,c),s in zip(stats.items(),seq):
            t=next((i for i,j in enumerate(s,1) if ys[j]),4);c['trials']+=t;c['first_legal']+=ys[s[0]];tr.append(t)
        tag='better' if tr[2]<tr[1] else 'worse' if tr[2]>tr[1] else 'tie';ct[tag]+=1
        if tag!='tie' and tag not in ex:ex[tag]=dict(ctx=ctx,veto=veto,scores=scores,legal=ys,orders=seq)
    base=run(n,selection=test);out=dict(record=base['record'],path=base['path'],counts=ct,policies=stats,examples=ex,hidden_reads_for_ranking=0);print(out,flush=True);return out
if __name__=='__main__':
    out=[];n=100
    for _ in range(3):
        row=measure(n);out.append(row);n=row['record']+1
    (T/'ramsey_marked_port_order.json').write_text(json.dumps(out,indent=2)+'\n')
