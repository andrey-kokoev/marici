"""Construct two columns jointly on the fixed 15-core. No column enumeration."""
from itertools import combinations
from derive_frame_extension import main as fixture
from check_longest_segment_growth import independence

def derive(g):
    n=len(g); eligible={i for i,row in enumerate(g) if row.bit_count()<5}
    assert all(g[i].bit_count()==4 for i in eligible) # each can be used just once
    def blue(q):return all(not(g[i]>>j&1) for i,j in combinations(q,2))
    fives=[set(q)&eligible for q in combinations(range(n),5) if blue(q)]
    split={tuple(sorted(q)) for q in fives if len(q)==2}; assert min(map(len,fives))==2
    used=set().union(*(set(p) for p in split));constraints=split|{(i,j) for i,j in combinations(sorted(used),2) if g[i]>>j&1}
    side={min(used):0} # The two new vertices can exchange names.
    while True:
        prev=len(side)
        for i,j in sorted(constraints):
            for u,v in ((i,j),(j,i)):
                if u in side:assert side.setdefault(v,1-side[u])==1-side[u]
        for q in fives:
            for b in (0,1):
                if any(side.get(i)==b for i in q):continue
                left=q-side.keys();assert left
                if len(left)==1:side[left.pop()]=b
        if prev==len(side):break
    s,t=({i for i in side if side[i]==b} for b in (0,1));assert all(s&q and t&q for q in fives)
    missed=next(q for q in combinations(sorted(set(range(n))-s-t),4) if blue(q));print('split pairs',sorted(split),'additional old red pairs',sorted(constraints-split),'result',sorted(s),sorted(t),'forces new red edge:',missed)
    rows=g[:]+[0,0];
    for i,j in [(i,n) for i in s]+[(i,n+1) for i in t]+[(n,n+1)]:rows[i]|=1<<j;rows[j]|=1<<i
    assert all(not(rows[i]&rows[j]) for i,j in combinations(range(n+2),2) if rows[i]>>j&1)
    a=independence(rows)((1<<(n+2))-1);assert a==5;print('verified',n+2,'max blue',a)

if __name__=='__main__':
    src=fixture();derive([(src[i]>>2)&32767 for i in range(2,17)])
