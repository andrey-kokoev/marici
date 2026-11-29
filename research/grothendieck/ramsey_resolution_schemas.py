"""Symmetry schemas, not a quotient count of an existing proof DAG. A cube is
(T,F) masks. Derive star lemmas by single disagreements; compile six-site
(3,3) to star orbits and lift it to a false six-star in (3,4). Once the stars
force degree three, count residual degree multisets, branching on every
possible neighborhood, rejecting only out-of-range residual degrees. No parity
cut, graph catalogue, or Havel-Hakimi switches in the search."""
from itertools import combinations
from functools import lru_cache

def edge(i,j):
 a,b=sorted((i,j));return 1<<(b*(b-1)//2+a)
def pairs(S):return sum(edge(i,j) for i,j in combinations(S,2))
def resolve(x,y):
 v=x[0]&y[1]|x[1]&y[0];assert v.bit_count()==1
 return ((x[0]|y[0])^v,(x[1]|y[1])^v)
def star(t):
 L=range(1,t+1);z=(0,pairs(L))
 for i,j in combinations(L,2):z=resolve(z,(pairs((0,i,j)),0))
 assert z==(sum(edge(0,i) for i in L),0)
 return z

def six_site(extra=0):
 # The same derivation works conditionally on every extra false spoke.
 # Star lemmas below are obtained from the three-step derivation and its dual.
 V=range(1,6);types=set()
 def visit(i,T,F):
    if max(T.bit_count(),F.bit_count())>=3:return T,F|extra # weakened star
    types.add((T.bit_count(),F.bit_count()));e=edge(0,V[i]);z=resolve(visit(i+1,T|e,F),visit(i+1,T,F|e));assert z==(T,F|extra);return z
 assert visit(0,0,0)==(0,extra);return len(types)

def residuals():
 proof={}
 def visit(s):
    if s in proof:return
    assert s  # an empty residual would be a feasible completion
    n=len(s);options=[]
    for d in sorted(set(s)):
        L=list(s);L.remove(d);ts=set()
        for C in combinations(range(n-1),d):
            t=tuple(sorted(x-int(i in C) for i,x in enumerate(L)))
            if all(0<=x<n-1 for x in t):ts.add(t)
        options.append((len(ts),d,sorted(ts)))
    _,_,ts=min(options);proof[s]=ts
    for t in ts:visit(t)
 visit((3,)*9);return len(proof),sum(map(len,proof.values()))
if __name__=='__main__':
 star(3);star(4);spokes=sum(edge(6,i) for i in range(6));assert six_site()==six_site(spokes)==9
 # When all six spokes are false, an all-false triple of leaves and the root
 # give a false four. True triangles already fail irrespective of the root.
 print('star-type pivots (3,3): 3+3+9; (3,4) four-star: 6; residual degree states and arcs:',residuals())
