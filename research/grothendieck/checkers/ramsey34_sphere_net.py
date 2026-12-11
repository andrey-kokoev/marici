"""SPHERE-03,01,02. Generate parents by legal vertex addition, deduplicate with igraph."""
from itertools import combinations
from collections import Counter
import igraph as ig

def pairs(s):return combinations(s,2)
def key(n,E):
    g=ig.Graph(n,list(E));return tuple(sorted(tuple(sorted(e)) for e in g.permute_vertices(g.canonical_permutation()).get_edgelist()))
def obligations(n,E):
    return [(True,sum(1<<i for i in e)) for e in sorted(E)]+[(False,sum(1<<i for i in q)) for q in combinations(range(n),3) if all(e not in E for e in pairs(q))]
def blocks(r,o):
    red,m=o;return (r&m)==(m if red else 0)
def rows(n,O):return [r for r in range(1<<n) if not any(blocks(r,o) for o in O)]
def sphere(V,E,T):
    if not V or len(V)-len(E)+len(T)!=2:return False
    if not ig.Graph(len(V),list(E)).is_connected():return False
    for v in V:
        ns={w for e in E if v in e for w in e if w!=v}; link=[tuple(i for i in t if i!=v) for t in T if v in t];deg=Counter(i for e in link for i in e)
        if len(ns)<3 or set(deg)!=ns or set(deg.values())!={2}:return False
        labels=sorted(ns);g=ig.Graph(len(ns),[(labels.index(i),labels.index(j)) for i,j in link]);
        if not g.is_connected():return False
    return True

def rigidity(n,E):
    selected=set()
    for a,b in pairs(range(n)):
        if (a,b) in E:
            if any((i,j) not in E and all(tuple(sorted((v,w))) not in E for v in (a,b) for w in (i,j)) for i,j in pairs(set(range(n))-{a,b})):selected.add((a,b))
        elif any(tuple(sorted((v,a))) in E and tuple(sorted((v,b))) in E for v in range(n) if v not in (a,b)):selected.add((a,b))
    faces=[q for q in combinations(range(n),3) if all(e in selected for e in pairs(q))];return len(selected),sphere(range(n),selected,faces)

def order_test(n,R):
    masks=range(1<<n);ok=[any(p&r==p for r in R) for p in masks];L={frozenset(q for q in masks if ok[p|q]) for p in masks if ok[p]};P=[s for s in L if not(all(s<=t for t in L) or all(t<=s for t in L))];P.sort(key=len);V=range(len(P));E={(i,j) for i,j in pairs(V) if P[i]<P[j]};T=[t for t in combinations(V,3) if all(e in E for e in pairs(t))];h=[]
    for i in V:h.append(1+max((h[j] for j in range(i) if (j,i) in E),default=0))
    dim=max(h,default=0)-1;return len(P),dim,dim==2 and sphere(V,E,T)

def main():
    parents={1:{()}};cache={}
    for n in range(1,9):
        nxt=set()
        for g in sorted(parents[n]):
            E=set(g);O=obligations(n,E);R=rows(n,O);cache[n,g]=R
            for r in R:nxt.add(key(n+1,E|{(i,n) for i in range(n) if r>>i&1}))
        parents[n+1]=nxt
    print('parent counts', [len(parents[n]) for n in range(1,10)])
    for g in sorted(parents[8]):
        O=obligations(8,set(g));assert not rows(8,O)
        for o in O[:]:
            trial=[v for v in O if v!=o]
            if not rows(8,trial):O=trial
        witnesses=[rows(8,[v for v in O if v!=o])[0] for o in O];assert len(set(witnesses))==len(O)
        print('03 minimal cover (red,blue), private rows:',sum(r for r,m in O),sum(not r for r,m in O),len(witnesses))
    for n in range(1,9):
        tests=[rigidity(n,set(g)) for g in sorted(parents[n]) if n==8 or cache[n,g]];print('01 order, tested, spheres:',n,len(tests),sum(b for _,b in tests),'edge counts' if n==8 else '',[e for e,_ in tests] if n==8 else '')
    print('02 order 7 (classes after deletion, dimension, sphere):',Counter(order_test(7,R) for (n,g),R in cache.items() if n==7 and R));print('02 path:',order_test(5,rows(5,obligations(5,{(i,i+1) for i in range(4)}))))
if __name__=='__main__':main()
