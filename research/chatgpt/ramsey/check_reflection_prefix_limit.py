"""Check reflection extensions on every partial induced host and growth order."""
from itertools import combinations,permutations
from collections import Counter
from check_terminal_rule_next_host import induced,adj,forward_stages


def audit():
    V=set(range(13));seed=list(forward_stages(3,4,2))[-1];sig=(2,4,0,3,1,5,6,7)
    total=Counter();passes=Counter();fail_at=Counter();revivals=0
    for p in induced(seed,V):
        rest=tuple(V-set(p));ok={frozenset():True}
        for k in range(1,6):
            for S in combinations(rest,k):
                f=dict(zip(p,(p[j] for j in sig)));edges=tuple((i,j) for j in S for i in p)+tuple(combinations(S,2));hit=False
                for T in permutations(S):
                    f.update(zip(S,T))
                    if all(adj(i,j)==adj(f[i],f[j]) for i,j in edges):hit=True;break
                ok[frozenset(S)]=hit;total[8+k]+=1;passes[8+k]+=hit
        for path in permutations(rest):
            valid=[ok[frozenset(path[:k])] for k in range(1,6)]
            i=valid.index(False);fail_at[9+i]+=1;revivals+=any(valid[i+1:])
    print('order, passed, total:',[(k,passes[k],total[k]) for k in sorted(total)])
    print('first failing order:',fail_at,'paths with revival:',revivals)

if __name__=='__main__':audit()
