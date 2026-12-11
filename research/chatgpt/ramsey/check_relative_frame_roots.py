"""Unfold both endpoints into one local root frame at a time. No graph in read()."""
from collections import Counter,defaultdict
from itertools import combinations
from check_cga_isolated_root import shape,axes,flip
from check_relocated_root_row import delta,dot,det,active
from reflected_pair_evidence import DEFAULT
from check_mark_length_completion import setup,Solver


def act(k,p):return p if k==0 else flip(p,axes[k-1])
def frame(u):
    # This experiment intentionally projects to one primary frame per site.
    i,k=DEFAULT.primary_role(u);return k,i


def read(u,v):
    k,i=frame(u);h,j=frame(v);a=shape[i];mark=delta(shape[(i+1)%5],a)
    # k^{-1}=k. In k's frame, h acts relative to k by k^{-1} h.
    moved=act(k,act(h,a));x=act(k,v);d=delta(moved,a)
    if moved==a:return active(i,j)
    if det(mark,d):return det(mark,delta(x,moved))==0
    return 0<dot(delta(x,a),d)<dot(d,d)


if __name__=='__main__':
    sites,_,o,m=setup();ids={e:i for i,e in enumerate(combinations(sites,2),1)};obs={e:(read(*e),read(*e[::-1])) for e in ids}
    c=[[ids[e] if b else -ids[e]] for e,b in (o|m).items()]
    for f in combinations(sites,4):
        r=[ids[e] for e in combinations(f,2)];c.extend([r,[-k for k in r]])
    with Solver(name='cadical195',bootstrap_with=c) as s:
        assert s.solve();model=set(s.get_model());s.add_clause([-k for k in model]);assert not s.solve()
    counts=Counter();g=defaultdict(dict)
    for e,(a,b) in obs.items():
        truth=ids[e] in model;counts['disagree' if a!=b else 'correct' if a==truth else 'wrong']+=1
        k,i=frame(e[0]);h,j=frame(e[1]);
        if k*h and k!=h and e not in (o|m):g[k,h,a,b].setdefault(truth,e)
    print(counts);print('mixed, unpinned with same two mirrors and readings:',next(((k,v) for k,v in g.items() if len(v)==2 and k[2]==k[3]),None))
