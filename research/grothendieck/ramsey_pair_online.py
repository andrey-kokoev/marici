"""Past-only chart for at most two new stays. No promised edges; multiplicities are not capped."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import comb,prod
from ramsey_gain_antichain import independent

@lru_cache(None)
def tests(H):return independent(H)

def handoff(n,h,cc):
    # Choose one minimum cover of the NEW graph only. All old positions are kept.
    e=len(h)-n;nh=tuple(x>>n for x in h[n:]);options=[]
    for u in tests(nh):
        q=e-u.bit_count()+sum(v for s,v in cc if (s>>n)&u);options.append((q,u))
    q,u=min(options);assert q<=2;t=u<<n
    if not t:return h,cc
    keep=[i for i in range(len(h)) if not (t>>i)&1];more=[s for s,v in cc if s&t for _ in range(v)];assert len(keep)+len(more)==n+q
    def rem(s):return sum(1<<i for i,v in enumerate(keep) if s>>v&1)
    def attached(i):return sum(1<<(len(keep)+j) for j,s in enumerate(more) if s>>i&1)
    H=tuple(rem(h[i])|attached(i) for i in keep)+tuple(rem(s) for s in more);c=Counter()
    for s,v in cc:
        if not s&t:c[rem(s)]+=v
    for i in range(n,len(h)):
        if t>>i&1:c[rem(h[i])|attached(i)]+=1
    return H,tuple(sorted(c.items()))


def advance(pop,n,A,used,letter):
    out=Counter();want=used+(letter=='S')
    for (H,c),z in pop.items():
        k=len(H)
        for D in tests(H):
            h=tuple(x|((D>>i&1)<<k) for i,x in enumerate(H))+(D,)
            for js in product(*(range(1 if D&s else v+1) for s,v in c)):
                cc=tuple(sorted([(s,v-j) for (s,v),j in zip(c,js) if v>j]+[(s|1<<k,j) for (s,v),j in zip(c,js) if j]))
                low=min(A+len(h)-n-t.bit_count()+sum(v for s,v in cc if s&t) for t in tests(h))
                if low==want:out[handoff(n,h,cc)]+=z*prod(comb(v,j) for (_,v),j in zip(c,js))
    return out


def tail(key,n,A,used):
    # Every maximum complement is specified by its part in H and at most two
    # ordinary labels. Only rare types ever need distinct virtual label IDs.
    H,c=key;L=len(H);offset=L;ids={};virtual={}
    for s,v in c:
        if v<=2:
            ids[s]=((1<<v)-1)<<offset
            for i in range(offset,offset+v):virtual[i]=s
            offset+=v
    unions={};allh=(1<<L)-1
    for t in tests(H):
        touched=[(s,v) for s,v in c if s&t];deficit=A+L-n-t.bit_count()+sum(v for s,v in touched)
        if deficit!=used:continue
        comp=(allh^t)|sum(ids[s] for s,v in touched);delta=Counter({comp:1})
        for x,w in unions.items():delta[x&comp]-=w
        for x,w in delta.items():unions[x]=unions.get(x,0)+w
        unions={x:w for x,w in unions.items() if w}
    out=Counter()
    for x,w in unions.items():
        extra=[s for i,s in virtual.items() if (x>>i)&1];core=x&allh;d=sum(1<<sum(not s&t for s in extra) for t in tests(H) if not t&~core);out[d]+=w
    return out


def after(pop,n,A,used):
    ans=Counter()
    for key,z in pop.items():
        for d,w in tail(key,n,A,used).items():ans[d]+=w*z
    return {d:w for d,w in sorted(ans.items()) if w}


def check(export=False):
    import json
    from pathlib import Path
    from ramsey_reachable_word_basis import code,delete,aut,grade,order_counts_cached
    root=Path(__file__).parent;profiles={}
    n=5;A=2;g=(18,5,10,20,9);start={(g,()):6};cut=advance(advance(start,n,A,0,'I'),n,A,0,'S');assert sum(cut.values())==606
    # No suffix length or promised second-cover data is used to form this cut.
    print('past-only cut',len(cut),'states',sum(cut.values()),'fillings')
    pop=advance(cut,n,A,1,'S');out=after(pop,n,A,2);assert sum(out.values())==900 and sum(d*w for d,w in out.items())==32400
    print('past-only second stay with b=0, outgoing coefficients',out);profiles['IISSS:1:0']=out
    # Reuse exactly the same first cut; do not return to a labeled child graph.
    pop=advance(advance(cut,n,A,1,'I'),n,A,1,'S');out=after(pop,n,A,2);assert sum(out.values())==389274 and sum(d*w for d,w in out.items())==18299790
    profiles['IISSS:1:1']=out;print('same cut, b=1, two-stay states',len(pop),'mass',sum(pop.values()))
    data=json.loads((root/'ramsey_shape_layer_8_9.json').read_text());gs=set(map(tuple,data['parent_adjacency']))
    for r in (8,7):gs={code(delete(g,i)) for g in gs for i in range(r)}
    profile=Counter();sources=0
    for g in gs:
        w=order_counts_cached(g).get('IIISSS',0)//aut(g)
        if not w:continue
        sources+=1;cut=advance({(g,()):w},6,3,0,'S');p=advance(cut,6,3,1,'S');profile.update(after(p,6,3,2))
    out={d:w for d,w in sorted(profile.items()) if w};assert sources==15;profiles['IIISSS:0:0']=out
    assert [sum(w*d**c for d,w in out.items()) for c in (0,1,3)]==[3240,118800,81136080]
    obj={k:{str(d):w for d,w in row.items()} for k,row in profiles.items()};dest=root/'ramsey_pair_crossing_tails.json'
    if export:dest.write_text(json.dumps(obj,indent=2)+'\n')
    else:assert obj==json.loads(dest.read_text())

if __name__=='__main__':
    import sys
    check('--export' in sys.argv)
