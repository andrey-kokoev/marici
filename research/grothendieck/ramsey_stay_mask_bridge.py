"""Stay -> reusable increase table, with subset inclusion-exclusion for disjointness.
No pairwise support compatibility table. Bit indices are sorted witness IDs.
"""
from collections import Counter,defaultdict
from ramsey_gain_mask_transport import readout,project
from ramsey_star_center_delta import families,PARENTS,independent,extend
from ramsey_singleton_destination_gate import graph_code


def subsets(x):
    t=x
    while True:
        yield t
        if not t:return
        t=(t-1)&x


def key(c):return tuple(sorted(c.items()))


def check(g):
    I=independent(g);a=max(map(int.bit_count,I));M=sorted(t for t in I if t.bit_count()==a);N=sorted(t for t in I if t.bit_count()==a-1)
    def mask(s,W):return sum(1<<i for i,w in enumerate(W) if not w&s)
    masks={s:(mask(s,M),mask(s,N)) for s in I};base=Counter(masks.values());incl=defaultdict(Counter)
    for t,(m,_) in masks.items():
        if m:
            for u in subsets(t):incl[u][m]+=1
    # Permutations of old labels preserving the parent give the same conditional
    # vector up to the induced permutation on witness IDs. For named tables use
    # the stronger sufficient key: signed multiplicities of equal inclusion vectors.
    terms={u:key(c) for u,c in incl.items()};dis_cache={};lower_cache={}; groups=defaultdict(list);fail=None
    checked=probes=entries=0;stay=0;next_keys=set()
    for s,(m,q) in masks.items():
        if m:continue
        stay+=1;sig=Counter()
        for u in subsets(s):
            probes+=1
            if u in terms:sig[terms[u]]+=(-1)**u.bit_count()
        sig=tuple(sorted((k,v) for k,v in sig.items() if v))
        if sig not in dis_cache:
            dis=Counter()
            for term,w in sig:
                for t,v in term:dis[t]+=w*v;entries+=1
            assert all(v>=0 for v in dis.values())
            dis_cache[sig]=+dis
        if q not in lower_cache:
            bit=[1<<i for i in range(len(N)) if q>>i&1];hist=Counter()
            for (t,v),num in base.items():
                b=t|(sum(1<<j for j,z in enumerate(bit) if z&v)<<len(M))
                if b:hist[b]+=num
            lower_cache[q]=hist
        H=lower_cache[q]+dis_cache[sig];child=extend(g,s);raw,lookup=readout(child);assert H==raw
        k=key(H);groups[k].append(s)
        # Compare choices and weights, not just total mass. Rebuild one named
        # grandchild per miss class; its maxima depend only on that class.
        reps={v:t for t,v in lookup.items() if v};weights=Counter(v for v in lookup.values() if v); predicted=Counter();actual=Counter()
        for R,num in H.items():
            dest=key(project(H,R));predicted[dest]+=num;actual[key(readout(extend(child,reps[R]))[0])]+=weights[R];checked+=1
        assert actual==predicted;next_keys.update(actual)
        if fail is None:
            for oldk,ss in groups.items():
                t=ss[0]
                if masks[t][1]==q and sum(dict(oldk).values())!=sum(H.values()):
                    fail=t,s,q,sum(dict(oldk).values()),sum(H.values());break
    merges=[ss for ss in groups.values() if len(ss)>1];witness=None
    for ss in merges:
        orig=graph_code(extend(g,ss[0]))
        for s in ss[1:]:
            if graph_code(extend(g,s))!=orig:witness=(ss[0],s);break
        if witness:break
    print('stays, near masks, child tables (indexed), shared tables, noniso example',stay,len(lower_cache),len(groups),len(merges),witness)
    print('subset keys, sparse entries, distinct vectors, probes, signed signatures, inner additions',len(incl),sum(map(len,incl.values())),len(set(terms.values())),probes,len(dis_cache),entries)
    print('first mass split',fail,'next class checks',checked,'next indexed tables',len(next_keys),flush=True)

if __name__=='__main__':
    for name,g,s,k in zip('AB',PARENTS,(9,17),(32,8)):
        for arms in ((2,k,2|k),(0,2|k,2|k)):
            h,I,_,_=families(g,s,arms);print(name,len(I),flush=True);check(h)
