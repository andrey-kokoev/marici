"""Certified residual merges by incidence counts, with no renaming search.
Refine colors on the bipartite graph of pair variables and signed demands.
If columns of each final color are identical, a multiset of typed row masks
in color coordinates determines the entire incidence graph up to bijection.
Otherwise abstain. Isolated unread variables are included in the key."""
from collections import Counter
from ramsey_global_overlap_fold import count

def indices(x):
 while x:
    b=x&-x;yield b.bit_length()-1;x-=b

def quotient(layer,P,unread,classes):
 if len(layer)<2:return layer
 vars=list(indices(unread&((1<<len(P))-1)));nv=len(vars);idx={v:i for i,v in enumerate(vars)}
 lookup={ids[0]:(c,tuple(idx[v] for v in indices(s))) for (c,s),ids in classes.items()}
 intern={};buckets={}
 for state,w in layer.items():
    rows=[lookup[h] for h in indices(state)];nbr=[[] for _ in vars];kinds=[0]*nv
    for j,(c,vs) in enumerate(rows,nv):
        nbr.append(vs);kinds.append(c+1)
        for i in vs:nbr[i].append(j)
    colors=kinds;num=len(set(colors))
    while True:
        nxt=[]
        for t,ns in zip(colors,nbr):
            key=(t,tuple(sorted(colors[i] for i in ns)));nxt.append(intern.setdefault(key,len(intern)+3))
        colors=nxt;m=len(set(colors))
        if m==num:break
        num=m
    twins={};ok=True
    for i,c in enumerate(colors[:nv]):
        ns=tuple(nbr[i]);ok &= twins.setdefault(c,ns)==ns
    if ok:
        sig=(tuple(sorted(Counter(colors[:nv]).items())),tuple(sorted((c,tuple(sorted({colors[i] for i in vs}))) for c,vs in rows)))
    else:sig=state
    rep,old=buckets.get(sig,(state,0));buckets[sig]=rep,old+w
 return dict(buckets.values())
if __name__=='__main__':
 for n in (6,7,8):print(n,count(n,3,4,quotient),flush=True)
