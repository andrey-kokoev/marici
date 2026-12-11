"""All arm cuts and forced link deductions; no search over colorings."""
from collections import Counter
from itertools import combinations
from check_38_rotating_supports import profiles


def check(s,on_open=None):
    n=len(s); pairs=list(combinations(range(n),2)); edges={e:1<<i for i,e in enumerate(pairs)}
    allowed=sum(b for (i,j),b in edges.items() if not(s[i]&s[j])); red=0
    clauses=set()
    for t in range(2,8):
        for group in combinations(range(n),t):
            if t<7:
                labels=0
                for i in group: labels |= s[i]
                if labels.bit_count()>=t: continue
            # All-blue would violate the cut, or (at size 7) join the root.
            clause=sum(edges[e] for e in combinations(group,2)) & allowed
            if not clause:return 'cut',0
            clauses.add(clause)
    while True:
        must=0
        for c in clauses:
            if c&red: continue
            a=c&allowed
            if not a:return 'forced',red.bit_count()
            if a&(a-1)==0:must |= a
        if not must:
            if on_open:return on_open(s,edges,clauses,allowed,red)
            return 'open',red.bit_count()
        red |= must
        nb=[0]*n
        for (i,j),b in edges.items():
            if red&b:nb[i]|=1<<j;nb[j]|=1<<i
        d=[nb[i].bit_count()+s[i].bit_count() for i in range(n)]
        if max(d)>7:return 'forced',red.bit_count()
        for (i,j),b in edges.items():
            if nb[i]&nb[j]:
                if red&b:return 'forced',red.bit_count()
                allowed &= ~b
            elif (d[i]==7 or d[j]==7) and not red&b:allowed &= ~b

if __name__=='__main__':
    counts=Counter();open_forced=Counter()
    def record(s):
        status,r=check(s);counts[status]+=1
        if status=='open':open_forced[r]+=1
    profiles(6,record);print(counts,open_forced)
