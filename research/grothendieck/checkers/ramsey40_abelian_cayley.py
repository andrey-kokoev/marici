"""Search all undirected abelian Cayley graphs of order 40 and degree 5..9.
A counted pattern is an inverse-closed connection set, not an isomorphism class.
Each reported exclusion has an explicit independent ten, found through vertex 0.
"""
from collections import Counter
from itertools import product


def independent(mask, k, adj):
    if k == 0:
        return 0
    while mask.bit_count() >= k:
        bit = mask & -mask
        mask ^= bit
        v = bit.bit_length()-1
        sub = independent(mask & ~adj[v], k-1, adj)
        if sub is not None:
            return sub | bit
    return None


def search(mods):
    vs = list(product(*(range(n) for n in mods)))
    index = {x:i for i,x in enumerate(vs)}
    add = [[index[tuple((a+b)%n for a,b,n in zip(x,y,mods))] for y in vs] for x in vs]
    inv = [row.index(0) for row in add]
    orbits = [[i] if inv[i]==i else [i,inv[i]] for i in range(1,40) if i<=inv[i]]
    stats=Counter(); full=(1<<40)-1
    def visit(pos, ds, mask):
        if len(ds)>=5:
            stats['triangle-free']+=1
            adj=[sum(1<<row[d] for d in ds) for row in add]
            rest=independent(full & ~(1|mask),9,adj)
            if rest is None:
                raise RuntimeError(('candidate',mods,ds))
            witness=rest|1
            assert witness.bit_count()==10 and all(not(witness&adj[v]) for v in range(40) if witness>>v&1)
            stats['excluded']+=1
        for j in range(pos,len(orbits)):
            nxt=ds+orbits[j]
            if len(nxt)>9:continue
            newmask=mask|sum(1<<u for u in orbits[j])
            # A triangle translates to 0, x, x+y, with x,y,x+y in the connection set.
            if any(newmask>>add[x][y]&1 for x in nxt for y in nxt):continue
            visit(j+1,nxt,newmask)
    visit(0,[],0)
    print(mods,dict(stats),flush=True)

if __name__=='__main__':
    for mods in [(40,), (20,2), (10,2,2)]:search(mods)
