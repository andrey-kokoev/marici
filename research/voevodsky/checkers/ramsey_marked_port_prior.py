"""Train on counts of identical veto/score/legality patterns; evaluate frozen priors."""
from itertools import permutations
from ramsey_marked_port_order import orders,run,T,json,Counter

P=list(permutations(range(4)))
model=T/'ramsey_marked_port_prior_fit.json'

def sample(n):
    cells=Counter()
    def observe(p,F,ctx,label):
        _,v,s=orders(p,F,ctx);y=tuple(label(j) for j in range(4));assert not any(a and b for a,b in zip(v,y));cells[tuple(v),tuple(s),y]+=1
    row=run(n,selection=observe);return row['record'],row['path'],cells

def policy(pi,v,s,mode):
    if mode=='literal':return pi
    if mode=='veto':return sorted(pi,key=v.__getitem__)
    return sorted(pi,key=lambda j:(v[j],s[j]))

def trials(order,y):return next((i for i,j in enumerate(order,1) if y[j]),4)

def fit(cells,mode):
    agg=Counter()
    for (v,s,y),k in cells.items():agg[v,y]+=k
    return min((sum(k*trials(policy(pi,v,(),mode),y) for (v,y),k in agg.items()),pi) for pi in P)

def train():
    allcells=Counter();ids=[]
    for n in (100,101,102):
        i,_,c=sample(n);assert i==n;ids.append(i);allcells.update(c)
    out=dict(records=ids,contexts=allcells.total(),port_offset=22)
    for mode in ('literal','veto'):
        total,pi=fit(allcells,mode);out[mode]=dict(order=pi,trials=total)
    model.write_text(json.dumps(out,indent=2)+'\n');print(out)

def test():
    f=json.loads(model.read_text());out=[];n=103
    for _ in range(3):
        i,path,cells=sample(n);n=i+1;tot=Counter();first=Counter();pair=Counter()
        for (v,s,y),k in cells.items():
            ts=[]
            for mode in ('literal','veto','exposure'):
                pi=f['literal' if mode=='literal' else 'veto']['order'];o=policy(pi,v,s,mode);t=trials(o,y);tot[mode]+=k*t;first[mode]+=k*y[o[0]];ts.append(t)
            pair['better' if ts[2]<ts[1] else 'worse' if ts[2]>ts[1] else 'tie']+=k
        row=dict(record=i,path=path,contexts=cells.total(),trials=tot,first_legal=first,paired=pair,hindsight_veto_best=fit(cells,'veto'),ranking_hidden_reads=0);out.append(row);print(row)
    (T/'ramsey_marked_port_prior_test.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':
    import sys
    {'train':train,'test':test}[sys.argv[1]]()
