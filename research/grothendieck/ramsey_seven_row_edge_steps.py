"""Row 7: count marked positive edges whose deletion stays or moves right.
By reversal these are also the within-cell and between-cell insertion counts.
"""
from itertools import combinations
from collections import Counter

def run():
    pairs=sorted(combinations(range(7),2),key=lambda e:e[1]);edge={p:1<<i for i,p in enumerate(pairs)}
    def graphs(n,m,ind):
        if n==7:
            yield m,max(x.bit_count() for x in ind);return
        for s in ind:
            yield from graphs(n+1,m|sum(edge[i,n] for i in range(n) if s>>i&1),ind+[x|1<<n for x in ind if not x&s])
    alpha=dict(graphs(0,0,[0]));h=Counter(); ranges={};arrivals=set();exits=set()
    for m,a in alpha.items():
        h[a,'count']+=1;t=m;k=0
        while t:
            b=t&-t;t-=b;step=alpha[m^b]-a;assert step in (0,1);k+=step
            if step:arrivals.add(m^b);exits.add(m)
        h[a,'right']+=k;h[a,'stay']+=m.bit_count()-k;h[a,'mobile']+=bool(k);ranges.setdefault(a,set()).add(m.bit_count())
    for m in arrivals & exits:h[alpha[m],'both']+=1
    for m in arrivals:h[alpha[m],'arrive']+=1
    for a in sorted(ranges):print(a,*(h[a,i] for i in ('count','stay','right','mobile','arrive','both')),sorted(ranges[a]))
if __name__=='__main__':run()
