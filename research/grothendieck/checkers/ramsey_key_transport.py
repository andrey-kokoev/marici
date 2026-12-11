"""Test key transport, then compute the finest transportable quotient of the keys."""
from itertools import combinations, permutations, product
from ramsey_rooted_mark_orbits import key


def run(h,k):
    edges=list(combinations(h,2));keys=sorted({key(*e) for e in edges});K=[keys.index(key(*e)) for e in edges]
    lookup={frozenset(e):i for i,e in enumerate(edges)}
    rules=[(bad,[K[lookup[frozenset(e)]] for e in combinations(q,2)]) for size,bad in ((3,1),(k,0)) for q in combinations(h,size)]
    b=next(b for b in product((0,1),repeat=len(keys)) if all(any(b[i]!=bad for i in ix) for bad,ix in rules))
    m=[b[i] for i in K]; group=[]
    for p in permutations(h):
        g=dict(zip(h,p));image=[lookup[frozenset((g[x],g[y]))] for x,y in edges]
        if all(m[j]==m[i] for i,j in enumerate(image)):group.append(image)
    def stable(labels,g):return len(set(zip(labels,(labels[j] for j in g))))==len(set(labels))
    # Generate all equalities required by translates of original equal-key pairs.
    labels=K.copy()
    for g in group:
        for i,j in combinations(range(len(K)),2):
            if K[i]==K[j]:
                a,b0=labels[g[i]],labels[g[j]]
                if a!=b0:labels=[a if x==b0 else x for x in labels]
    assert all(stable(labels,g) for g in group)
    assert len(set(zip(labels,m)))==len(set(labels))
    blocks=[([keys[j] for j in sorted({K[i] for i in range(len(K)) if labels[i]==c})], m[labels.index(c)]) for c in sorted(set(labels))]
    print('headers, keys, group, exact transports, quotient blocks:',len(h),len(keys),len(group),sum(stable(K,g) for g in group),len(blocks));print(blocks)

if __name__=='__main__':
    run([1,-1,-2,2,3],3);run([1,-1,-2,2,3,-3,-4,4],4)
