"""Two-step destination signatures on larger mixed-arrow slices, budget four."""
from collections import Counter,defaultdict
from itertools import combinations_with_replacement
from ramsey_gain_antichain import independent,extend
from ramsey_cover_forward import rebase


def signature(g):
    I=independent(g);a=max(x.bit_count() for x in I);k=len(g)-a
    # D[m] flags independent supports disjoint from witness m.
    D={m:sum(1<<i for i,t in enumerate(I) if not m&t) for m in I};top=[m for m in I if m.bit_count()==a];near=[m for m in I if m.bit_count()==a-1];U=0
    for m in top:U|=D[m]
    out=Counter()
    for i,s in enumerate(I):
        inc=(U>>i)&1;child_k=k+1-inc
        if child_k>4:continue
        if inc:
            z=0
            for m in top:
                if not m&s:z|=D[m]
            h=z.bit_count()
        else:
            z=U
            for m in near:
                if not m&s:z|=D[m]
            h=z.bit_count()+(U&D[s]).bit_count()
        out[child_k,h,len(I)+D[s].bit_count()-h if child_k<4 else 0]+=1
    return tuple(sorted(out.items()))


def templates(n,k):
    # k<=3; enumerate every cover/neighbor multiset, discard nonminimal covers,
    # deduplicate by canonical unlabelled cover key from the forward checker.
    seen=set();pairs=[(i,j) for i in range(k) for j in range(i)]
    for bits in range(1<<len(pairs)):
        H=[0]*k
        for b,(i,j) in enumerate(pairs):
            if bits>>b&1:H[i]|=1<<j;H[j]|=1<<i
        if any(H[i]&H[j] for i,j in pairs if H[i]>>j&1):continue
        I=independent(H)
        for types in combinations_with_replacement(I,n-k):
            c=Counter(types)
            if any(sum(v for s,v in c.items() if s&t)<t.bit_count() for t in I):continue
            key=rebase(H,c)
            if key in seen:continue
            seen.add(key);g=H[:]+list(types)
            for j,s in enumerate(types,k):
                for i in range(k):g[i]|=((s>>i)&1)<<j
            yield tuple(g)


def main():
    from ramsey_cover_merge import transfer,next_signature
    from ramsey_reachable_word_basis import grade
    from ramsey_cover_forward import from_graph
    G,T=transfer()
    for i,g in enumerate(G[8]):
        if 8-grade(g)>3:continue
        ref=Counter()
        for j,w in T[8][i].items():ref[next_signature(G[9][j])]+=w
        assert signature(g)==tuple(sorted(ref.items()))
    for n in (9,10):
        for k in (1,2,3):
            gs=([g for g in G[9] if 9-grade(g)==k] if n==9 else templates(n,k));groups=defaultdict(list);count=0
            if n==9:assert {from_graph(g) for g in gs}=={from_graph(g) for g in templates(n,k)}
            for g in gs:
                sig=signature(g)
                if count==0:
                    ref=Counter(next_signature(extend(g,s)) for s in independent(g));assert sig==tuple(sorted(ref.items()))
                groups[sig].append(g);count+=1
            print(n,k,count,len(groups),flush=True)
            for sig,pair in groups.items():
                if len(pair)>1:print('witness',pair[:2],sig,flush=True);break

if __name__=='__main__':main()
