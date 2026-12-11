"""Root-free transition on the increase branch. A bit indexes a maximum witness,
not a graph vertex. Store only nonempty miss masks and their multiplicities.
"""
from collections import Counter
from ramsey_star_center_delta import PARENTS,families,independent,extend
from ramsey_pure_increase_profile import profile


def readout(g):
    I=independent(g);a=max(map(int.bit_count,I));M=sorted(s for s in I if s.bit_count()==a)
    mask=lambda s:sum(1<<j for j,m in enumerate(M) if not s&m)
    h=Counter(mask(s) for s in I);h.pop(0,None)
    return h,{s:mask(s) for s in I}


def project(H,R):
    # Compact surviving witness IDs, in their old order. No graph argument.
    ids=[1<<j for j in range(R.bit_length()) if R>>j&1];out=Counter()
    for t,w in H.items():
        if t&R:out[sum(1<<i for i,b in enumerate(ids) if b&t)]+=w
    return out


def coefficients(H):
    # Intersection cardinalities via superset sums, grouped by value.
    out=Counter()
    for u in range(1,1<<max(H).bit_length()):
        j=sum(w for t,w in H.items() if u&t==u)
        out[j]+=1 if u.bit_count()%2 else -1
    return {j:c for j,c in sorted(out.items()) if c}


def main():
    root,*_=families(PARENTS[0],9,(2,32,34));n=len(root)
    parent=extend(extend(root,0),1<<n);base,named=readout(parent);profiles=[]
    for z in (8,34):
        R=named[z];H=project(base,R);child=extend(parent,z);direct, lookup=readout(child)
        assert H==direct;coeff=coefficients(H);assert coeff==profile(child);profiles.append(coeff)
        # Update every populated source class with no labels; compare with every
        # named increasing extension. Sorting lifted maxima preserves witness order.
        next_states={t:project(H,t) for t in H};actual=Counter()
        for v,t in lookup.items():
            if not t:continue
            grandchild=extend(child,v);actual[t]+=1
            assert next_states[t]==readout(grandchild)[0]
        assert actual==H
        print('support,miss mask, kept maxima, types, increases, distinct next states',z,R,R.bit_count(),len(H),sum(H.values()),len({tuple(sorted(h.items())) for h in next_states.values()}));print('coefficients',coeff)
    delta={j:profiles[1].get(j,0)-profiles[0].get(j,0) for j in sorted(profiles[0].keys()|profiles[1].keys())};print('delta',{j:c for j,c in delta.items() if c});R=named[8];print('lost supports by number of missed witnesses', sorted(Counter({i:sum(w for t,w in base.items() if not t&R and t.bit_count()==i) for i in range(1,5)}).items()))

def profile_collision():
    # Two triangle-free parents found in the eight-label shape catalogue.
    parents=[(32,16,136,68,130,65,168,84),(64,160,160,144,72,6,17,14)]
    cs=[];ds=[]
    for g in parents:
        H,lookup=readout(g);cs.append(coefficients(H));d=Counter()
        for t,w in H.items():d[sum(project(H,t).values())]+=w
        assert d==Counter(sum(readout(extend(g,s))[0].values()) for s,t in lookup.items() if t)
        ds.append(d)
    assert cs[0]==cs[1] and [d[24] for d in ds]==[0,5]
    print('same all-depth profile, different weight to 24 next increases',cs[0],ds)

if __name__=='__main__': main(); profile_collision()
