"""Forward growth, no stored graphs. One segment = a chordless red path.
Two new arms take alternating vertices. Choose the longest legal segment first;
ties use the lexicographically first labeling. Freeze old links at every stage.
"""
from functools import lru_cache
from itertools import combinations


from ramsey_matrix_layout import by_label


def paths(g, pool, *, layout=None):
    # pool is a mask of construction labels in either input format.
    g=by_label(g,layout)
    out = []
    def walk(p, available):
        if len(p)>=2 and p[0]<p[-1]:out.append(tuple(p))
        last=p[-1]; steps=available & g[last]
        while steps:
            b=steps & -steps;steps ^= b
            walk(p+[b.bit_length()-1], available & ~g[last] & ~b)
    for i in range(len(g)):
        if pool>>i&1:walk([i],pool & ~(1<<i))
    return sorted(out,key=lambda p:(-len(p),p))


def independence(g):
    @lru_cache(None)
    def alpha(mask):
        if not mask:return 0
        b=mask & -mask; tail=mask^b
        return max(alpha(tail),1+alpha(tail & ~g[b.bit_length()-1]))
    return alpha


def stage(g,k,overlap=False,root_fill=False,*,layout=None):
    g=by_label(g,layout)
    n=len(g); full=(1<<n)-1;alpha=independence(g); assert alpha(full)<k-1
    # A blue set with selected arms may also use old vertices outside their union.
    # A blue set containing the root uses no arms and at most alpha(full) others.
    def legal(arms):
        unions=[(0,0)]
        for a in arms:unions += [(mask|a,size+1) for mask,size in unions]
        return all(size+alpha(full^mask)<k for mask,size in unions)
    arms=[];chosen=[];pool=full
    while len(arms)+2<k:
        for p in paths(g,pool):
            pair=[sum(1<<v for v in p[t::2]) for t in (0,1)]
            if legal(arms+pair):break
        else:break
        arms+=pair;chosen.append(p)
        if not overlap:pool &= ~(pair[0]|pair[1])
    out=list(g)+[0]*(1+len(arms))
    for j,a in enumerate(arms,n+1):
        out[j]=a|(1<<n);out[n]|=1<<j
        for v in range(n):
            if a>>v&1:out[v]|=1<<j
    if root_fill:
        # Old vertices touched by an arm cannot meet the root. Among those
        # left, link a maximal independent set in label order. This adds no
        # triangle, removes no old edge, and cannot increase a blue clique.
        eligible=full
        for a in arms:eligible &= ~a
        while eligible:
            b=eligible & -eligible;v=b.bit_length()-1
            out[n]|=b;out[v]|=1<<n;eligible &= ~(b|g[v])
    assert all(not(out[i]&out[j]) for i,j in combinations(range(len(out)),2) if out[i]>>j&1)
    blue=independence(out)((1<<len(out))-1);assert blue<k
    return out,chosen,blue

if __name__=='__main__':
    import sys
    overlap='--overlap' in sys.argv
    g=[2,1]
    for k in range(3,10):
        n=len(g);g,p,b=stage(g,k,overlap,'--root-fill' in sys.argv);print(k,n,len(g),[len(q) for q in p],b,flush=True)
