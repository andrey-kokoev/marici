"""At the first (3,5) stop, relax one shared key at a time; check all named obstructions."""
from itertools import combinations
from collections import defaultdict
from ramsey34_directed_readout_growth import key,T

def grow(n):
    H=[1,-1];queue=[]
    while len(H)<n:
        for x in H:
            for y in H[1:2]+H[:1]+H[2:]:
                z=T(x,y)
                if z not in H and z not in queue:queue.append(z)
        H.append(queue.pop(0))
    return H

H=grow(11);edges=list(combinations(H,2));groups=defaultdict(list)
for i,e in enumerate(edges):groups[key(*e)].append(i)
clauses=[(size,[edges.index(e) for e in combinations(q,2)]) for size in (3,5) for q in combinations(H,size)]

def solve(relax):
    return solve_labels([i if i in relax else key(*e) for i,e in enumerate(edges)],clauses)

def solve_labels(labels,clauses):
    ids={k:i for i,k in enumerate(dict.fromkeys(labels))};C=[(size==3,sum(1<<i for i in {ids[labels[j]] for j in es})) for size,es in clauses];U=(1<<len(ids))-1
    def go(r,b):
        while True:
            prev=r|b
            for tri,c in C:
                if c&(b if tri else r):continue
                free=c&~(r|b)
                if not free:return None
                if free&(free-1)==0:
                    if tri:b|=free
                    else:r|=free
            if r|b==prev:break
        if r|b==U:return r
        bit=(U&~(r|b));bit &= -bit
        v=go(r,b|bit);return v if v is not None else go(r|bit,b)
    v=go(0,0)
    if v is not None:
        red={j for j,k in enumerate(labels) if v>>ids[k]&1};assert all(any((j in red)==(size==5) for j in es) for size,es in clauses);return red

if __name__=='__main__':
    assert solve(set()) is None
    print('headers',H,'keys',len(groups))
    for k,js in sorted(groups.items()):
        if len(js)<2:continue
        w=solve(set(js));print(k,len(js),'FAIL' if w is None else 'PASS',end='')
        if w is not None:
            single=[edges[j] for j in js if solve({j}) is not None];print(' single-edge releases:',single,'red among split:',[edges[j] for j in js if j in w],end='')
        print()
    shared=sorted(k for k,js in groups.items() if len(js)>1)
    repairs=[];small=[]
    for a,b in combinations(shared,2):
        if solve(set(groups[a]+groups[b])) is not None:
            repairs.append((a,b))
            for i in groups[a]:
                for j in groups[b]:
                    if solve({i,j}) is not None:small.append((edges[i],edges[j],a,b))
    print('repairing key pairs',len(repairs),'of',len(shared)*(len(shared)-1)//2,repairs)
    print('two-edge releases',len(small),'first',small[:1])
