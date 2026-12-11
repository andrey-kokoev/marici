"""Evaluate the cover formula on the proved templates; no graph generation.
Number labels start at 1 in the template definitions. F is a subdivided claw.
"""
from collections import Counter, defaultdict
from itertools import product

P3=[(1,2),(2,3)]; P4=P3+[(3,4)]; P5=P4+[(4,5)]
F=[(1,2),(1,3),(1,4),(4,5)]; E=P3+[(4,5)]
# (degree of new vertex v, edges in H after dropping isolates, vertices of H adjacent to v)
ROWS=[(5,E,[2,4]),(5,E,[1,3,4]),(4,P4+[(4,1)],[1,3]),
      (4,F,[1,5]),(4,F,[2,3,4]),(3,P5,[1,3]),(3,P5,[1,4]),
      (3,P4+[(5,6)],[1,3,5]),(3,[(1,2),(1,3),(1,4),(5,6)],[2,5]),
      (3,F,[2]),(3,P4+[(4,1),(1,5)],[2,4,5])]


def cover_spectrum(D,H,S):
    h=max(max(e) for e in H); n=h+1+D-len(S); v=h+1
    edges=H+[(v,u) for u in S]+[(v,u) for u in range(h+2,n+1)]
    # A vertex cover: v plus one color of each bipartite component of H.
    color={}
    for x in range(1,h+1):
        if x in color:continue
        todo=[x];color[x]=0
        while todo:
            z=todo.pop()
            for a,b in H:
                if a!=z and b!=z:continue
                y=a+b-z
                if y not in color:color[y]=1-color[z];todo.append(y)
                assert color[y]!=color[z]
    C=[v]+[u for u in color if color[u]==1]; bit={u:1<<i for i,u in enumerate(C)}
    types=Counter(sum(bit.get(a+b-u,0) for a,b in edges if u in (a,b)) for u in range(1,n+1) if u not in bit)
    internal=[bit[a]|bit[b] for a,b in edges if a in bit and b in bit]; ind=[s for s in range(1<<len(C)) if all(s&e!=e for e in internal)]
    out=set();ws=list(types)
    for T in ind:
        for r in product(*[(types[w],) if T&w else range(types[w]+1) for w in ws]):
            out.add(sum(1<<sum(i for w,i in zip(ws,r) if not w&A) for A in ind if not A&T))
    assert max(out)==1<<(n-2);return n,out


def main():
    levels=defaultdict(set)
    for row in ROWS:
        n,bs=cover_spectrum(*row);levels[n].update(bs)
    p={3,4,5,6,8};levels[8].update(x*y for x in p for y in p)
    rules=defaultdict(set)
    for n,bs in sorted(levels.items()):
        for b in bs:
            e=(b&-b).bit_length()-1; q=b>>e
            if q not in (1,3,5):rules[q].add((e,n-2-e))
    for q,opts in sorted(rules.items()):
        print(q,sorted(x for x in opts if not any(y!=x and y[0]<=x[0] and y[1]<=x[1] for y in opts)))

if __name__=='__main__':main()
