"""Sufficient upper bound for append-only growth. If all next rows must
miss X, all pairs of them must miss each other, and all miss both ends of
an old second edge also missed by X, then at most one more row can be added.
Run the same test on both parents. No future-row budget or role labels."""
from check_spoke_five_release_records import run,enum,K

def audit(route,d):
    g=run(route,False);V=set(range(28));F=set.intersection(*g[24:]);L=enum(g,set(),0,[]);X=enum(g,F,d,[]);ix={z:i for i,z in enumerate(L)};full=(1<<len(L))-1;hits=[sum(1<<j for j,z in enumerate(L) if i in z) for i in V];blk={}
    tri={b:[(q,(hits[q[0]]&hits[q[1]]&hits[q[2]]) if b else full&~(hits[q[0]]|hits[q[1]]|hits[q[2]])) for q in K(range(28),3) if all((j in g[i])==b for i,j in K(q,2))] for b in (False,True)}
    def blocked(z,b):
        if (z,b) not in blk:
            w=0;s=z if b else V-z
            for q,t in tri[b]:
                if all(i in s for i in q):w|=t
            blk[z,b]=w
        return blk[z,b]
    rejected=[];pools=set();examples=[]
    for x in X:
        nofirst=blocked(x,True);pool=full^(nofirst&blocked(x,False))
        if not pool:continue
        pairs=[(i,j) for i,j in K(sorted(V-x),2) if j not in g[i] and not pool&(hits[i]|hits[j])];
        if not pairs:continue
        rows=[z for i,z in enumerate(L) if pool>>i&1];
        if any(pool&~blocked(z,True) for z in rows):continue
        # A candidate that cannot join ANY peer cannot occur in an extension by two.
        if any(not (nofirst>>ix[z]&1) and pool&~blocked(z,False) for z in rows):continue
        rejected.append(x);pools.add(pool)
        if not examples:examples.append((pool.bit_count(),pairs))
    print(route,'rows capped at 30',len(rejected),'distinct pools',len(pools),'first certificate',examples,flush=True);return frozenset(rejected)
if __name__=='__main__':
    for via,d in [((3,5),6),((4,4),4)]:audit(via,d)
