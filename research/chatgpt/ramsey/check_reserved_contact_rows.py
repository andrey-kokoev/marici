"""Plan two rows jointly on a fixed graph. Measurements of attainable order are external."""
from itertools import combinations
from check_live_contact_guard import trial,bad


def reserve(g, pivot, d):
    # x meets pivot in U, y meets pivot in D, and xy is U.
    n=len(g); known={(i,j):j in g[i] for i,j in combinations(range(n),2)}
    known.update({(pivot,n):not d,(pivot,n+1):d,(n,n+1):not d})
    # A clause (bits, red) requires at least one of its entries to be red==red.
    edges=[(i,j) for j in (n,n+1) for i in range(n) if (i,j) not in known]; pos={e:i for i,e in enumerate(edges)}
    cs=set()
    for size,red in ((4,True),(5,False)):
        for new in ((n,), (n+1,), (n,n+1)):
            for old in combinations(range(n),size-len(new)):
                bits=0
                for e in combinations(old+new,2):
                    if e in known:
                        if known[e]!=red:break
                    else: bits|=1<<pos[e]
                else:cs.add((bits,not red))
    remaining=(1<<len(edges))-1
    while remaining:
        if any(not b for b,_ in cs):return None
        weights=[[[0]*5 for _ in range(2)] for _ in edges]
        for b,c in cs:
            size=b.bit_count()
            while b:
                x=b&-b;b-=x;weights[x.bit_length()-1][int(c)][size-1]+=1
        i=max((i for i in range(len(edges)) if remaining>>i&1),key=lambda i:(max(weights[i]),min(weights[i]),-i))
        red=weights[i][1]>=weights[i][0]; known[edges[i]]=red; bit=1<<i;remaining^=bit
        cs={(b&~bit,c) for b,c in cs if not (b&bit and c==red)}
    if cs:return None
    h=[set() for _ in range(n+2)]
    for (i,j),c in known.items():
        if c:h[i].add(j);h[j].add(i)
    assert bad(h,n) is None
    return h

if __name__=='__main__':
    full,_=trial(17);g=[r&set(range(18)) for r in full[:18]];h=reserve(g,17,False)
    if h:print('joint rows',[sorted(r) for r in h[-2:]])
    else:print('stalled')
