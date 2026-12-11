"""Audit the existing directed-edge input, not a modified writer. Compare
outputs under the unique pentagon map carrying the marked directed edge."""
from itertools import permutations,combinations
from check_cross_route_return import initial_pair,two_arm_step,run
from ramsey_forward_constructor import shared_square
p,_=two_arm_step(initial_pair());base=(0,1);edges=[(i,j) for i in range(5) for j in sorted(p[i])]
for via in ((3,5),(4,4)):
    _,ref,_=run(p,base,via);ns=24;_,C,U=shared_square(p,base)
    for e in edges:
        _,m,_=run(p,e,via);mp,=[f for f in permutations(range(5)) if (f[0],f[1])==e and all((j in p[i])==(f[j] in p[f[i]]) for i,j in combinations(range(5),2))];f=dict(enumerate(mp));_,c,u=shared_square(p,e);f.update(zip(C+U,c+u));
        # Preserve all writes through 17 by their role order; later internal
        # batch positions can be permuted within the final batch.
        for j in range(8,17):f[j]=j
        val=lambda m,i,j:m[tuple(sorted((i,j)))];assert all(val(ref,i,j)==val(m,f[i],f[j]) for i,j in combinations(f,2));
        def extend(k):
            if k==ns:return True
            for w in range(17,ns):
                if w not in f.values() and all(val(ref,k,j)==val(m,w,v) for j,v in f.items()):
                    f[k]=w
                    if extend(k+1):return True
                    del f[k]
            return False
        assert extend(17),(via,e)
    print(via,'all',len(edges),'frames agree through 17 in write order and on the marked 24 up to isomorphism')
