"""Construct the 4->5 boundary, then test what survives the +2 move. No catalogue input."""
from collections import Counter
from itertools import combinations,combinations_with_replacement
from math import comb,factorial
from functools import lru_cache
from pathlib import Path
import json
from ramsey_child_centered_layer import canon,delete
from ramsey_gain_antichain import independent,extend

@lru_cache(None)
def canonical(g):return canon(g)[0]
@lru_cache(None)
def labels(g):return factorial(len(g))//canon(g)[1]

def cycle(n):return tuple((1<<((i-1)%n))|(1<<((i+1)%n)) for i in range(n))
def edges(g):return sum(map(int.bit_count,g))//2
def supports(g):
    I=independent(g);a=max(map(int.bit_count,I));T=[s for s in I if s.bit_count()==a];return [s for s in I if all(s&t for t in T)]

def induced(g,vs):return tuple(sum(((g[i]>>v)&1)<<j for j,v in enumerate(vs)) for i in vs)

def seven_eight():
    p=cycle(5);P={};Q=set();W=Counter();rows=[]
    for x,y in combinations_with_replacement(sorted(independent(p),key=lambda x:(x.bit_count(),x)),2):
        for b in range(2):
            if b and x&y:continue
            g=extend(extend(p,x),y|(b<<5));
            if max(map(int.bit_count,independent(g)))==3:P.setdefault(canonical(g),((x,y,b),g))
    z=cycle(7);P[canonical(z)]=(None,z)
    C5=canonical(p)
    for g0,(template,g) in P.items():
        passing=supports(g);hrow=[]
        for s in independent(g):
            rest=tuple(i for i in range(7) if not s>>i&1);b=induced(g,rest)
            # For size three the complement must be 2K2, P4 or C4.
            d=tuple(sorted(map(int.bit_count,b)))
            local=(len(b)==5 and canonical(b)==C5) or (len(b)==4 and d in ((1,1,1,1),(1,1,2,2),(2,2,2,2)))
            assert local==(s in passing)
        for s in passing:
            h=canonical(extend(g,s));Q.add(h);W[h]+=labels(g0);hrow.append((s,edges(h)))
        rows.append((template,labels(g0),hrow))
    assert all(W[h]==labels(h) for h in Q);assert len(Q)==len({edges(h) for h in Q})
    return P,Q,W,rows

def bounded_step(level,cap):
    kids=set()
    for g in level:
        I=independent(g);maxima=[s for s in I if s.bit_count()==cap]
        for s in I:
            d=s.bit_count()
            # Can construct each child with a vertex of minimum degree last.
            if d>cap or any((r.bit_count()+((s>>i)&1))<d for i,r in enumerate(g)):continue
            if any(not s&t for t in maxima):continue
            kids.add(canonical(extend(g,s)))
    return kids

def has_boundary(h,Q):return any(canonical(delete(delete(h,j),i)) in Q for i,j in combinations(range(len(h)),2))

def no_pentagon_band(n):
    # Fixed labeled shortest odd cycle. Allow every extension of alpha<=4 that
    # introduces no triangle or pentagon (also allow 7-cycles on the C9 branch).
    gs=[cycle(n)];sizes=[1]
    for t in range(n,10):
        new=[]
        for g in gs:
            paths={1<<i|1<<j for i,j in combinations(range(t),2) if any(g[u]&g[j]&~(1<<i) for u in range(t) if g[i]>>u&1 and u!=j)}
            I=independent(g);mx=[s for s in I if s.bit_count()==4]
            for s in I:
                if not any(s&p==p for p in paths) and not any(not s&m for m in mx):new.append(extend(g,s))
        gs=new;sizes.append(len(gs))
    return sizes

def main(pentagon_exe=None):
    P,Q,W,rows=seven_eight();print('seven: (extra masks and pair sign), labelings, (support, child edges)');print(*rows,sep='\n');print('eight:',sorted((edges(k),v) for k,v in W.items()),flush=True)
    assert all(not supports(h) for h in Q);assert len(P)==9 and sum(map(labels,P))==13842
    # The second boundary can be built through all 9-label alpha<=4 parents.
    level={()};L={}
    for n in range(1,11):
        level=bounded_step(level,4)
        if n>=5:L[n]=level
    reachable={h for h in level if has_boundary(h,Q)}
    print('10: shapes, labeled',len(level),sum(map(labels,level)),'contain an 8-boundary',len(reachable),sum(map(labels,reachable)),flush=True)
    def has_pentagon(h):
        return any(sorted(map(int.bit_count,induced(h,vs)))==[2]*5 for vs in combinations(range(len(h)),5))
    nofive=[h for h in level if not has_pentagon(h)];print('pentagon-free',len(nofive),sum(map(labels,nofive)),flush=True)
    disjoint=canonical(cycle(5)+tuple(x<<5 for x in cycle(5)));assert disjoint in level and disjoint not in reachable
    for s in (7,9):
        sizes=no_pentagon_band(s);print('C5-free from C'+str(s),sizes,flush=True);assert sizes[-1]==0
    assert not nofive
    band=level.copy()
    for n in range(11,15):
        band=bounded_step(band,4);print('boundary continuation, order/classes/labeled',n,len(band),sum(map(labels,band)),flush=True)
        assert bool(band)==(n<14);L[n]=band
    if pentagon_exe:
        import subprocess
        for n in range(10,15):
            m=n-5;inputs=''.join(' '.join(map(str,(m,labels(g),*g)))+'\n' for g in L[m]);cmd=[pentagon_exe]+(['--exterior'] if n!=10 else [])
            lines=subprocess.check_output(cmd,input=inputs,text=True).splitlines();bucket={int(q):int(w) for q,w in (line.split() for line in lines)};hist=Counter()
            for g in L[n]:
                q=sum(all(t.bit_count()==2 for t in induced(g,vs)) for vs in combinations(range(n),5));hist[q]+=labels(g)
            assert set(hist)==set(bucket) and all(q*hist[q]==comb(n,5)*12*w for q,w in bucket.items())
            if n==10:assert min(hist)==2
            print('pentagon formula checked per multiplicity:',n,sorted(hist),flush=True)
    # First catalogue access: compare outputs, never select the construction.
    D=json.loads(Path(__file__).with_name('ramsey_shape_layer_8_9.json').read_text());reference={tuple(g) for g,a in zip(D['parent_adjacency'],D['parent_grade']) if a==3};assert Q==reference
    for n,tag in ((8,'parent'),(9,'child')):
        assert L[n]=={tuple(g) for g,a in zip(D[tag+'_adjacency'],D[tag+'_grade']) if a<=4}
    seven_ref={canonical(delete(g,i)) for g in D['parent_adjacency'] for i in range(8)};assert set(P)=={g for g in seven_ref if max(map(int.bit_count,independent(g)))==3}
    assert sum(map(labels,level))==2**2*3**3*7*23*38053
    return level

if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser();ap.add_argument('--pentagon-exe');main(ap.parse_args().pentagon_exe)
