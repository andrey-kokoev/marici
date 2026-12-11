"""Test both definitions of transport on concrete partial incidence graphs.
The reflection acts on links; the directed mark selects it and is not fixed by it."""
from itertools import combinations,product
from collections import Counter


def audit():
    rim=set(range(5));o=5;vs=rim|{o};adj=lambda i,j:(i-j)%5 in (1,4)
    base={i:{j for j in rim if adj(i,j)} for i in rim};base[o]=set()
    def add(g,x,r):return {**{v:(ns|{x} if v in r else ns.copy()) for v,ns in g.items()},x:set(r)}
    def erase(g,x):return {v:ns-{x} for v,ns in g.items() if v!=x}
    def legal(g):return not any(all(j in g[i] for i,j in combinations(q,2)) for q in combinations(g,3)) and not any(all(j not in g[i] for i,j in combinations(q,2)) for q in combinations(g,4))
    def image(g,f):return {f[v]:{f[w] for w in ns} for v,ns in g.items()}
    rows=[{o}|set(q) for k in range(6) for q in combinations(rim,k)];stats=Counter()
    for a,d in product(rim,(-1,1)):
        a,h,n,b,w=[(a+i*d)%5 for i in range(5)];s={a:b,b:a,h:n,n:h,w:w,o:o}
        for A,B in product(rows,repeat=2):
            # Name the slots by contact with the mark tail, not by time.
            if a not in A or a in B:continue
            left=add(base,6,A);right=add(base,7,B);end=add(left,7,B)
            if not legal(end):continue
            fixed=dict(s,**{});fixed.update({6:6,7:7});swap={**s,6:7,7:6}
            if image(end,fixed)==end:f=fixed;mode='fixed'
            elif image(end,swap)==end:f=swap;mode='exchange'
            else:continue
            assert legal(left) and legal(right) and add(right,6,A)==end
            assert image(left,f)==(left if mode=='fixed' else right)
            assert image(right,f)==(right if mode=='fixed' else left)
            # Reverse the schedule 'tail-contact first' using only live incidences.
            last,=end[o]-end[a];back=erase(end,last);assert back==left
            first,=back[o];assert erase(back,first)==base
            stats[mode]+=1
    print(stats);assert stats=={'fixed':10,'exchange':10}

if __name__=='__main__':audit()
