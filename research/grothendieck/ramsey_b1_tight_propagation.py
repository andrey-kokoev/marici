"""Propagate compulsory misses; never form the product of the four groups."""
from ramsey_b1_bridge_budget import inds,weights,json,Path

def labels(s):return tuple(i for i in range(17) if s>>i&1)
def mask(v):return sum(1<<i for i in v)
N=json.loads(Path(__file__).with_name('ramsey_bound_six_four_arms.json').read_text())['cores']['B1']['masks'];N[0]^=16;N[4]^=1
T=inds(N,131071^(1<<15));fives=[t for t in T if t.bit_count()==5];F=[s for s in T if not any(s!=u and s&u==s for u in T)]
for B in map(mask,[(0,3,4,7,9),(0,3,4,9,11)]):
    z=weights([s for s in F if all((s|B)&t for t in fives)],[t for t in fives if B&t]);assert len(z)==sum(z.values())==4
    # Include even nonmaximal rows: enlarging a row might otherwise create a second bridge.
    G=[[s for s in T if s&17!=17 and all((s|B)&t for t in fives) and [t for t in z if not s&t]==[u]] for u in z]
    def run(G,trace=False):
        G=[ls[:] for ls in G]
        while all(G):
            changed=False
            for t in sorted(T,key=lambda t:(-t.bit_count(),t)):
                missing=[j for j,g in enumerate(G) if all(not(s&t) for s in g)]
                k=6-t.bit_count()-int(not B&t)
                if len(missing)>k:
                    if trace:print('conflict',labels(t),missing,k)
                    return None
                if len(missing)!=k:continue
                for j,g in enumerate(G):
                    if j in missing:continue
                    keep=[s for s in g if s&t]
                    if len(keep)!=len(g):
                        if trace:print('tight',labels(t),'missing',missing,'filter',j,len(g),'to',len(keep))
                        G[j]=keep;changed=True
            if not changed:return G
    print('bridge',labels(B),'all group sizes',list(map(len,G)))
    H=run(G,True);print('after',None if H is None else list(map(len,H)))
    if H:
        # A larger member of the SAME group preserves its assigned miss and can only help.
        H=[[s for s in g if not any(s!=u and s&u==s for u in g)] for g in H];H=run(H,True);print('after dominance',H and list(map(len,H)))
        for candidate in H[0]:
            probe=run([[candidate],*H[1:]])
            print('first-group control',labels(candidate),probe and list(map(len,probe)))
        # Construct by the same propagation after each least-mask commitment; no backtracking.
        for j in range(len(H)):
            if len(H[j])>1:
                H[j]=[min(H[j])];H=run(H);print('choose',j,'remaining',H and list(map(len,H)))
                if not H:break
        if H:print('witness',[labels(g[0]) for g in H]);assert all(t.bit_count()+sum(not t&s for s in [B]+[g[0] for g in H])<=6 for t in T)
