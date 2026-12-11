"""All legal order-23 extensions of three specified order-18 prefixes.
The witness test at 24 uses only cliques with at least two of 0..14.
Independent of SAT. Run: python -B check_order18_switch_families.py
"""
from functools import lru_cache
from itertools import combinations
from check_guard_row_pairs import row_masks
from check_quartet_alternatives import host,legal
from check_square_pivot_limit import example

OLD=(1<<15)-1
BASE=(1<<18)-1


def contains(s,k,first,g):
    if k==1:return bool(s)
    while s:
        bit=s&-s;s-=bit;n=g[bit.bit_length()-1]
        if contains(s&(n if first else ~n),k-1,first,g):return True
    return False


def audit(f,case):
    # Do not use any input edge after vertex 17.
    f={e:v for e,v in f.items() if e[1]<18};legal(f,18)
    g=[sum(1<<j for j in range(18) if j!=i and f[tuple(sorted((i,j)))]) for i in range(18)]
    def rows(n):return row_masks([{j for j in range(n) if g[i]>>j&1} for i in range(n)])
    @lru_cache(None)
    def old(s,k,first):return contains(s,k,first,g)
    def trial(rows,r,j):
        out=[];mask=(1<<j)-1
        for t in rows:
            if not old(t&r&OLD,2,True):out.append(t|(1<<j))
            misses=mask&~(t|r);a=misses&OLD
            if old(a,3,False):continue
            tail=misses&~OLD
            while tail:
                bit=tail&-tail;tail-=bit
                if old(a&~g[bit.bit_length()-1],2,False):break
            else:out.append(t)
        return out
    weak=rows(15)
    for j in range(15,18):weak=trial(weak,g[j],j)
    counts=[0,0];ALL=(1<<23)-1
    def common(seq):
        t=ALL
        for r in seq:t&=r
        return t
    def classify(rs):
        assert (1<<13)-1 in rs  # legal against the restricted tests
        if contains(common(~r for r in rs),4,False,g):counts[0]+=1;return
        counts[1]+=1;possible=[]
        for j in range(15,23):
            pos=[r for r in rs if r>>j&1];neg=[r for r in rs if not (r>>j&1)]
            if not pos or not neg:continue
            hit=common(pos)&g[j];miss=common(~r for r in neg)&~(g[j]|1<<j)
            if contains(hit,2,True,g) and contains(miss,3,False,g):possible.append(j)
            if (case,j) in [('cap',16),('square',15)]:
                def clique(labels,pool,first):return all(pool>>v&1 for v in labels) and all(bool(g[v]>>w&1)==first for v,w in combinations(labels,2))
                if case=='cap':assert clique((7,15),hit,True) and clique((13,17,18),miss,False)
                else:assert any(clique((9,k),hit,True) for k in range(18,23)) and clique((14,16,18),miss,False)
        assert possible and (case=='double' or {'square':15,'cap':16}[case] in possible)
    def has(s,k,first):
        if k==1:return bool(s)
        if s<=BASE:return old(s,k,first)
        i=s.bit_length()-1;s^=1<<i
        return has(s&(g[i] if first else ~g[i]),k-1,first) or has(s,k,first)
    def extend(j,opts,rs):
        mask=(1<<j)-1
        for r in opts:
            nxt=[]
            if j<22:
                for t in opts:
                    if (t&BASE)<(r&BASE):continue
                    if not has(t&r,2,True):nxt.append(t|1<<j)
                    if not has(mask&~(t|r),3,False):nxt.append(t)
                if not nxt:continue
            # Most partial hosts have no legal 23. Defer trial rows until
            # a descendant needs them; the lower adjacency bits stay fixed.
            @lru_cache(None)
            def weak_next():return trial(rs(),r,j)
            for i in range(j):g[i]=(g[i]&~(1<<j))|(((r>>i)&1)<<j)
            g.append(r)
            if j==22:classify(weak_next())
            else:extend(j+1,nxt,weak_next)
            g.pop()
    extend(18,rows(18),lambda:weak);return tuple(counts)

if __name__=='__main__':
    for case,f,want in [('cap',host(),(307,4)),('square',example(),(373,10)),('double',host(True),(3364,12))]:
        got=audit(f,case);print(case,got,flush=True);assert got==want
