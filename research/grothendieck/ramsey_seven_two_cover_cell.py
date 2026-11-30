"""Classify seven-label Exactly 5 by its nonisolated part; verify the two arrows."""
from collections import Counter
from itertools import combinations

def classified():
    n=7; pairs=list(combinations(range(n),2)); bits={e:1<<i for i,e in enumerate(pairs)}
    masks=set()
    for i,j in pairs:
        allowed=[b for e,b in bits.items() if i in e or j in e]
        choices=[0]
        for b in allowed:choices += [x|b for x in choices]
        masks.update(choices)
    for m in masks:
        adj=[set() for _ in range(n)]
        for e,b in bits.items():
            if m&b:i,j=e;adj[i].add(j);adj[j].add(i)
        active={i for i in range(n) if adj[i]};edges=m.bit_count()
        if not edges or max(map(len,adj))==edges or any(adj[i]&adj[j] for i in active for j in adj[i]):continue
        i=next(iter(active));side={i:0};stack=[i]
        while stack:
            i=stack.pop()
            for j in adj[i]:
                if j not in side:side[j]=1-side[i];stack.append(j)
                else:assert side[i]!=side[j]
        kind='two stars' if len(side)<len(active) else ('small side' if min(sum(side.values()),len(side)-sum(side.values()))==2 else 'double star')
        # A minimum cover containing last label exists iff remaining edges have a common endpoint.
        old=[set(e) for e,b in bits.items() if m&b and 6 not in e]
        up=bool(set.intersection(*old)) if old else True
        yield m,kind,up

def census():
    return Counter((kind,up) for _,kind,up in classified())

if __name__=='__main__':
    h=census();print(h);assert sum(h.values())==19131 and sum(c for (_,up),c in h.items() if up)==6141
