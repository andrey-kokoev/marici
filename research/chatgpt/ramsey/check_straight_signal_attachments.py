"""Do the two straight residual signals choose enough red attachments?
Separate finite rings n=3..40. Launch from the +1 red offset (and its mirror
implicitly). At each tick try both fronts, in the stated fixed tie order.
Accept an undirected offset unless it creates a red triangle. No blue-target
feedback or backtracking. Test the completed graph exactly, not just samples.
"""
from math import gcd
from check_longest_segment_growth import independence


def make(n,step,sign=1,passes=1,ticks=None,phase=0,drift=0):
    full=(1<<n)-1; offsets=[1] if n>3 else [];mask=((1<<1)|(1<<(n-1))) if offsets else 0 # keep seed if legal
    def rot(x,d):return ((x<<d)|(x>>(n-d)))&full
    for _ in range(passes):
        seen=set(offsets) # retain accepted links; reconsider all rejected proposals
        for t in range(n//gcd(gcd(step,drift),n) if ticks is None else ticks+1):
            for front in (sign,-sign):
                pos=(1+phase+t*(drift+step*front))%n;d=min(pos,n-pos)
                if not d or d in seen:continue
                seen.add(d);test=mask|1<<d|1<<(n-d)
                if any(test&rot(test,e) for e in offsets+[d]):continue
                mask=test;offsets.append(d)
    rows=[rot(mask,i) for i in range(n)]
    assert all(not (rows[i]&rows[j]) for i in range(n) for j in range(i) if rows[i]>>j&1)
    # Translation takes any largest blue clique to one containing vertex zero.
    alpha=1+independence(rows)(full&~(1|mask))
    return alpha,sorted(offsets)

if __name__=='__main__':
    for step,sign in [(1,1),(3,1),(3,-1)]:
        runs={n:make(n,step,sign) for n in range(3,41)}
        print('step',step,'first front',sign,'largest observed for k=3..9:',[max(n for n,(a,_) in runs.items() if a<k) for k in range(3,10)],'n35:',runs[35])
