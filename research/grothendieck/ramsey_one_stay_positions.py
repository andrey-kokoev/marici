"""All three stay positions from counts of good subsets, stratified by new edges.
No child graphs: bit i is a possible third old support. Enumerate one edge pattern
per isomorphism class and restore the multiplicity of its labelings.
"""
from collections import Counter
from itertools import combinations
from ramsey_singleton_destination_gate import collect, independent


def bins(g, *, require_good_pair=False):
    I=independent(g); a=max(map(int.bit_count,I)); full=(1<<len(I))-1
    avoid={s:sum(1<<i for i,t in enumerate(I) if not s&t) for s in I}
    M,N=([s for s in I if s.bit_count()==k] for k in (a,a-1))
    def union(F):
        z=0
        for m in F:z |= avoid[m]
        return z
    good=union(M); pair={s:union(m for m in M if not m&s) for s in I}; out=Counter()
    for ix,x in enumerate(I):
        mx=[m for m in M if not m&x]; nx=[m for m in N if not m&x]
        for iy,y in enumerate(I):
            k=int(bool(mx))+((good>>iy)&1); xy=(pair[x]>>iy)&1
            all3=union(m for m in mx if not m&y); near=union(m for m in nx if not m&y)
            # Indexed pairs are 12,13,23. For one edge use 12; for a star use 12,13.
            for e in range(3):
                if e and x&y:continue
                legal=avoid[x] if e==2 else full
                p=int(not e)*xy; A=pair[x] if e!=2 else 0; B=pair[y]
                # Exactly a+2: some good pair or a near witness; no good triple.
                legal &= ((full if p else A|B) | (0 if e or require_good_pair else near)) & ~(0 if e else all3)
                if not legal:continue
                for d,mask in enumerate((~(A|B),A^B,A&B)):
                    z=legal&mask
                    for inc,v in enumerate((z&~good,z&good)):
                        if v:out[e,k+inc,p+d]+=v.bit_count()*(1 if e==0 else 3)
    return out


def positions(out):
    by={}
    for e in range(3):
        v=[0,0,0]
        for (f,s,p),n in out.items():
            if e==f:
                for i,w in enumerate((3-s,s-p,p)):v[i]+=w*n
        assert all(x%3==0 for x in v)
        by[e]=tuple(x//3 for x in v)
    assert sum(map(sum,by.values()))==sum(out.values())
    return by

if __name__=='__main__':
    groups,_=collect()
    for k in (256,260):
        for g,(name,_,_) in sorted(groups[k].items()):
            b=bins(g); by=positions(b); totals=tuple(map(sum,zip(*by.values())))
            assert totals[1]=={(256,'A'):1654348,(256,'B'):1621132,(260,'A'):1672861,(260,'B'):1632101}[k,name]
            print(k,name,'occupied bins',len(b),'positions',by,'totals',totals,flush=True)
