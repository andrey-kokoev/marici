"""Exact restricted s=3 boundary count per named partition and over all partitions."""
from collections import Counter, defaultdict
from itertools import product
from math import comb

def run():
    groups=defaultdict(list)
    def grow(i,ind,rows):
        if i==8:
            key=tuple(v>>3 for v in rows[3:]); ns=tuple(sum(((v>>j)&1)<<k for k,v in enumerate(rows[3:])) for j in range(3));groups[key].append(ns);return
        for s in ([0] if i<3 else ind):
            ext=[t|1<<i for t in ind if not t&s]
            if all(t.bit_count()<=3 for t in ext):grow(i+1,ind+ext,rows+[s])
    grow(0,[0],[]);hist=Counter()
    for group in groups.values():
        for l,r in product(group,repeat=2):hist[sum(not(x&y) for x in l for y in r)]+=1
    subtotal=sum(v*(1<<f) for f,v in hist.items());partitions=comb(11,3)*comb(8,3)
    print(sorted(hist.items()),subtotal,partitions,subtotal*partitions)
if __name__=='__main__':run()
