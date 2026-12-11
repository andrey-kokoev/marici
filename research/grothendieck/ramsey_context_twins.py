"""Test old-label transpositions on a parent-derived suffix predicate, not on G.
Pattern and order as in the mixed rectangle test. An equality of reduced Boolean
diagrams certifies equality on every named suffix, including forbidden ones.
"""
from collections import defaultdict
from functools import reduce
from itertools import combinations
from ramsey_symbolic_orbit_weights import Algebra
from ramsey_mixed_live_grade import compile_state,parents,direct,trim


def audit(g):
    order=(0,2,1,3);q=(2,1,0,0);n=len(g);I,raw=compile_state(g,q);A=(1<<len(I))-1
    start=trim((A,)*4,[tuple(b if j>>i&1 else A for i in order) for j,b in raw],True)
    level={():start}
    for _ in range(2):
        level={p+(I[z],):t for p,(d,boxes) in level.items() for z in range(len(I)) if d[0]>>z&1 and (t:=trim(d[1:],[b[1:] for b in boxes if b[0]>>z&1],True)) is not None}
    ref=defaultdict(set)
    for w in direct(g,q):ref[w[0],w[2]].add((w[1],w[3]))
    B=Algebra(2*n);AND=B.conj;NOT=B.neg
    def OR(x,y):return NOT(AND(NOT(x),NOT(y)))
    def literal(k,v):return B.node(k,not v,v)
    def term(j,s):return reduce(AND,(literal(n*j+i,(s>>i)&1) for i in range(n)),1)
    atoms=[[term(j,s) for s in I] for j in range(2)];catalog={}
    def axis(j,m):
        if (j,m) not in catalog:catalog[j,m]=reduce(OR,(x for z,x in enumerate(atoms[j]) if m>>z&1),0)
        return catalog[j,m]
    def diagram(st):
        (d,e),bs=st;y=AND(axis(0,d),axis(1,e))
        for a,b in bs:y=AND(y,NOT(AND(axis(0,a),axis(1,b))))
        return y
    def swap(s,i,j):return s^(((1<<i)|(1<<j)) if (s>>i^s>>j)&1 else 0)
    perms={}
    for i,j in combinations(range(n),2):
        if not ((g[i]^g[j])&~((1<<i)|(1<<j))):continue # exclude all parent swap symmetries
        p=list(range(2*n))
        for k in (0,n):p[i+k],p[j+k]=p[j+k],p[i+k]
        perms[i,j]=tuple(p)
    last=defaultdict(set);groups=counts=0;examples=[]
    for st in set(level.values()):
        r=diagram(st);ps=[p for p,t in level.items() if t==st];words=ref[ps[0]]
        assert B.count(r)==len(words) and all(B.eval(r,x|(y<<n)) for x,y in words)
        for x in {s for s,_ in words}:
            allowed=frozenset(y for s,y in words if s==x)
            # Derive final domain from residual rectangles, not replay.
            z=I.index(x);m=st[0][1]
            for a,b in st[1]:
                if a>>z&1:m&=~b
            assert allowed=={y for k,y in enumerate(I) if m>>k&1}
            last[m].update(pre+(x,) for pre in ps)
        good=[]
        for (i,j),p in perms.items():
            if B.move(r,p)!=r:continue
            active=any(swap(x,i,j)!=x for x,y in words) # changes the next named arm
            if not active:continue
            good.append((i,j));x,y=next((x,y) for x,y in sorted(words) if swap(x,i,j)!=x)
            assert (swap(x,i,j),swap(y,i,j)) in words
            for pre in ps:
                if all(swap(z,i,j)==z for z in pre):examples.append((len(words),pre,(i,j),(x,y),(swap(x,i,j),swap(y,i,j))))
        groups+=bool(good);counts+=len(good)
    print('states, with active extra swap, state-swap pairs',len(set(level.values())),groups,counts,'fixed-prefix example',min(examples) if examples else None)

    hits=0;ex=[]
    for m,prefixes in last.items():
        r=axis(1,m);words=[s for z,s in enumerate(I) if m>>z&1];good=False
        for (i,j),p in perms.items():
            if B.move(r,p)!=r or all(swap(y,i,j)==y for y in words):continue
            good=True;y=next(y for y in words if swap(y,i,j)!=y);assert swap(y,i,j) in words
            for pre in prefixes:ex.append((not all(swap(z,i,j)==z for z in pre),len(words),pre,(i,j),y,swap(y,i,j)))
        hits+=good
    print('nonempty final states, with active extra swap, example',len(last),hits,min(ex) if ex else None)

if __name__=='__main__':
    for g in parents():audit(g)
