"""Compare legal and maximum-reaching next columns on the same [3,6] core."""
from collections import Counter,defaultdict
from itertools import combinations
from derive_frame_extension import main


def stats(g):
    independent=[0]
    for i,row in enumerate(g):independent += [s|1<<i for s in independent if not s&row]
    assert max(s.bit_count() for s in independent)<=5
    five=[s for s in independent if s.bit_count()==5]
    misses=[sum(not (s&t) for t in five) for s in independent]
    return [s for s,m in zip(independent,misses) if not m],min(misses)

def attach(g,s):
    n=len(g);return [row|((s>>i&1)<<n) for i,row in enumerate(g)]+[s]

def labels(s):return [i for i in range(s.bit_length()) if s>>i&1]

def run():
    a=main()
    for omit in combinations(range(17),2):
        ids=[i for i in range(17) if i not in omit];g=[sum((a[i]>>j&1)<<k for k,j in enumerate(ids)) for i in ids];branches=stats(g)[0];bins=defaultdict(list);hist=Counter()
        for s in branches:
            h=attach(g,s);nexts,miss=stats(h);hist[len(nexts)]+=1;bins[tuple(sorted(r.bit_count() for r in h))].append((s,nexts,miss))
        for ds,group in bins.items():
            dead=next((x for x in group if not x[1]),None);live=next((x for x in group if x[1]),None)
            if not(dead and live):continue
            print('omitted',omit,'survivors in original label order',ids,'histogram (number of next columns: number of branches)',dict(sorted(hist.items())));print('shared degrees',Counter(ds))
            for s,ns,miss in [dead,live]:print('red neighbors',labels(s),'next columns',len(ns),'minimum missed fives',miss)
            s,ns,_=live;last=ns[0];nxt,miss=stats(attach(attach(g,s),last));print('example last column',labels(last),'further legal columns',len(nxt),'min missed fives',miss);return
    raise RuntimeError('no contrasting branches with the same degrees')
if __name__=='__main__':run()
