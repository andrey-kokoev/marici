"""Exact local decision table and single-edge interventions. No access to source exterior colors. Feasibility = hit every positive clause, with no all-red exterior triangle."""
from functools import lru_cache
from itertools import combinations

def analyze(ctx,cs,starts,tris,union,solve,replay,view,ct,examples):
    edges=[];m=union
    while m:b=m&-m;edges.append(b);m-=b
    vals={};piv=0;pivproof=[]
    for m in range(1<<len(edges)):
        on=sum(b for i,b in enumerate(edges) if m>>i&1);off=union^on;w=solve([a&~off for a in starts if not a&on],[t&~on for t in tris]);
        if w is None:continue
        w|=on;assert w&union==on;ans=all(c&w for c in cs);vals[m]=ans;replay(ctx,w,ans)
    assert set(vals.values())=={False,True}
    for i,b in enumerate(edges):
        # Compare two states with identical off-list colors. The smaller one must satisfy the starts; the larger must also be triangle-free. To fail in the smaller state some entire slide clause containing b must be blue there.
        for c in cs:
            if not c&b:continue
            w=solve([a&~c for a in starts]+[a&~c for a in cs if not a&b],[t&~b for t in tris]);
            if w is None:continue
            assert not w&c;replay(ctx,w,False);replay(ctx,w|b,True);piv|=1<<i;pivproof.append(dict(link=view(b)[0],failure_red=view(w)));break
    diff={a^b for a in vals for b in vals if vals[a]!=vals[b]};subsets=sorted(range(1<<len(edges)),key=lambda s:(s.bit_count(),s));S=next(s for s in subsets if all(d&s for d in diff));assert piv&~S==0;fixed=S.bit_count()
    @lru_cache(None)
    def depth(cases):
        if len({vals[c] for c in cases})<=1:return 0
        opts=[]
        for i in range(len(edges)):
            l=tuple(c for c in cases if c>>i&1);r=tuple(c for c in cases if not c>>i&1)
            if l and r:opts.append(1+max(depth(l),depth(r)))
        return min(opts)
    d=depth(tuple(vals));assert 1<=d<=fixed;ct['fixed_read_total']+=fixed;ct['pivotal_total']+=piv.bit_count();ct['adaptive_worst_total']+=d;ct['fixed_saving_cases']+=fixed<len(edges);ct['adaptive_extra_saving_cases']+=d<fixed;ct['pivotal_bound_met_cases']+=piv.bit_count()==fixed
    tag='strict_fixed_saving' if fixed<len(edges) else 'all_fixed_needed';tags=[tag]+(['adaptive_saving'] if d<fixed else [])+(['pivotal_gap'] if piv.bit_count()<fixed else []);
    for tag in tags:
        if tag not in examples or len(edges)>len(examples[tag]['list']):examples[tag]=dict(contacts=ctx,list=[view(b)[0] for b in edges],minimum=[view(b)[0] for i,b in enumerate(edges) if S>>i&1],adaptive_depth=d,pivotal_controls=pivproof,admissible_patterns=[dict(bits=format(m,'0%db'%len(edges))[::-1],legal=v) for m,v in sorted(vals.items())])
