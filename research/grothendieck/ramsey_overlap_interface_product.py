"""Signed allowed-boundary table. A piece covers all private edges while using
only allowed boundary edges. Tables multiply when triangle choices partition
by pieces. Core triangle counted once, in its own piece."""
from itertools import combinations, product
from math import prod
B=[(0,1),(0,2),(1,2)]
def edges(s):return frozenset(combinations(sorted(s),2))
def table(tri,private):
    T=list(map(edges,tri));w=[0]*8
    for mask in range(1<<len(T)):
        U=frozenset().union(*(t for j,t in enumerate(T) if mask>>j&1))
        if not private<=U:continue
        covered=sum(1<<i for i,e in enumerate(B) if e in U)
        for a in range(8):
            if not covered&~a:w[a]+=(-1)**mask.bit_count()
    return w

def tip(i,c):
    v=3+2*i;x=v+1
    tri=[(a,b,v) for a,b in B]+[(c,v,x)]
    return tri,frozenset().union(*map(edges,tri))-set(B)

def value(tables):return sum((-1)**(3-a.bit_count())*prod(t[a] for t in tables) for a in range(8))
if __name__=='__main__':
    core=table([(0,1,2)],set());tabs=[table(*tip(0,c)) for c in range(3)];print('one tip, distinguished C:',tabs[2],'core',core)
    for n in (1,2,3):
        for cs in product(range(3),repeat=n):
            v=value([core]+[tabs[c] for c in cs]);assert v==((1-(-1)**n) if len(set(cs))==1 else 0)
            pieces=[tip(i,c) for i,c in enumerate(cs)];tri=[(0,1,2)]+[t for ts,_ in pieces for t in ts];G=frozenset().union(*map(edges,tri));assert {edges(t) for t in combinations(range(3+2*n),3) if edges(t)<=G}==set(map(edges,tri));assert v==table(tri,G)[7]
        print(n,'tips:',3**n,'ordered orientations verified')
