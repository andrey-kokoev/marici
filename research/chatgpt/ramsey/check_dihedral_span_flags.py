"""Repeat a word of rotations R (x+1) and reflections F (-x) on the span
frame. Propose both transformed fronts at every tick. Store undirected links.
Run one full orbit of (tick mod n, orientation, shift, word index).
"""
from functools import lru_cache
from check_longest_segment_growth import independence

@lru_cache(None)
def verify(n,m):
    full=(1<<n)-1
    rows=[((m<<i)|(m>>(n-i)))&full for i in range(n)]
    assert all(not(rows[i]&rows[j]) for i in range(n) for j in range(i) if rows[i]>>j&1)
    return 1+independence(rows)(full&~(m|1))

def run(n,word,phase):
    full=(1<<n)-1;red=((1<<1)|(1<<(n-1))) if n>3 else 0
    seen=set();tested=set();t=0;sg=1;b=phase
    while (t%n,sg,b,t%len(word)) not in seen:
        seen.add((t%n,sg,b,t%len(word)))
        for h in (1,-1):
            p=(sg*(1+h*3*t)+b)%n;d=min(p,n-p)
            if not d or d in tested:continue
            tested.add(d);m=red|1<<d|1<<(n-d)
            if all(not(m&(((m<<j)|(m>>(n-j)))&full)) for j in range(1,n//2+1) if m>>j&1):red=m
        op=word[t%len(word)]
        if op=='R':b=(b+1)%n
        elif op=='F':sg=-sg;b=(-b)%n
        else:raise ValueError(op)
        t+=1
    return verify(n,red),red

if __name__=='__main__':
    for word in ['R','RF','RRF','RRRF','RRRRF','RFRRF']:
        rows=[(n,[run(n,word,p)[0] for p in range(n)]) for n in range(3,41)]
        for f in (lambda a:a[0],min):
            print(word,[max(n for n,a in rows if f(a)<k) for k in range(3,10)],'alpha35',f(dict(rows)[35]),flush=True)
