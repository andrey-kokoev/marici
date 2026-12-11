"""Find binary keep/flip links between disjoint forced shared triples."""
from itertools import combinations
from collections import defaultdict, Counter
from ramsey35_member_profile import catalogue


def scan(n, edges):
    g=set(edges)
    def red(i,j): return tuple(sorted((i,j))) in g
    fours=[set(t) for t in combinations(range(n),4) if not any(red(i,j) for i,j in combinations(t,2))]
    groups=set()
    for a,b in combinations(fours,2):
        if len(a&b)==3 and red(*sorted(a^b)): groups.add(tuple(sorted(a&b)))
    links=[]
    for a,b in combinations(sorted(groups),2):
        if set(a)&set(b): continue
        rows=[tuple(not red(i,j) for j in b) for i in a]
        if len(set(rows))!=2 or len(set(rows[0]))!=2 or any(r!=rows[0] and r!=tuple(not x for x in rows[0]) for r in rows): continue
        # Bit zero contains the smallest member of each triple.
        u=(a,tuple(i for i,r in zip(a,rows) if r==rows[0]))
        v=(b,tuple(j for j,x in zip(b,rows[0]) if x==rows[0][0]))
        links.append((u,v,int(not rows[0][0])))
    adj=defaultdict(list);cycles=odd=0
    for u,v,s in links:
        seen={u:0};stack=[u]
        while stack:
            x=stack.pop()
            for y,w in adj[x]:
                if y not in seen:seen[y]=seen[x]^w;stack.append(y)
        if v in seen:cycles+=1;odd+=seen[v]^s
        else:adj[u].append((v,s));adj[v].append((u,s))
    return links,cycles,odd

if __name__=='__main__':
    first=True
    for n in range(1,14):
        c=Counter()
        for idx,edges in enumerate(catalogue(n),1):
            links,cycles,odd=scan(n,edges)
            c.update({'parents':1,'with_link':bool(links),'links':len(links),'with_cycle':bool(cycles),'with_odd':bool(odd)})
            if links and first:print('first',n,idx,links[0],flush=True);first=False
        print(n,dict(c),flush=True)
