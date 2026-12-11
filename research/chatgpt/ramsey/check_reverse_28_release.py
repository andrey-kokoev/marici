"""Fix each legal copied 28. Find the least number of old entry contacts
that vertex 28 must miss; never change a link of the 28."""
from itertools import combinations,combinations_with_replacement
from collections import Counter
from pysat.solvers import Solver
from check_cross_route_return import run,initial_pair,two_arm_step
def unit_close(clauses,assumptions):
    z=set(assumptions)
    while True:
        forced=set()
        for cl in clauses:
            if not z.isdisjoint(cl):continue
            rem=[v for v in cl if -v not in z]
            if not rem:return None
            if len(rem)==1:forced.add(rem[0])
        if any(-v in forced for v in forced):return None
        if not forced-z:return z
        z|=forced

def default_ok(clauses,z,b):
    return all(any(l in z or (-l not in z and (l>0)==b) for l in cl) for cl in clauses)

p,_=two_arm_step(initial_pair());V=set(range(24));S=set(range(5));T={5,6,7}
for via in ((3,5),(4,4)):
    _,m,_=run(p,(0,1),via);g=[{j for j in V if i!=j and m[tuple(sorted((i,j)))]} for i in range(24)];F=S|T|{v for v in V-S-T if len(g[v]&T)==1 for t in g[v]&T if any(b in g[a] for a in (g[v]&S)-g[t] for b in (g[t]&S)-g[v])};pool=sorted({tuple(sorted(F|g[u])) for u in F});stats=Counter();cuts=Counter();example=None
    cuttest=Counter();batchtest=Counter();splitstats=Counter();roles=Counter();predict=Counter();examples={};appears=Counter();selected=Counter()
    quads=[(q,c) for c in [True,False] for q in combinations(range(24),4) if all((b in g[a])==c for a,b in combinations(q,2))];old=[[(i+1)*(-1 if c else 1) for i in q] for q,c in quads];tri=[q for q in combinations(sorted(F),3) if all(b in g[a] for a,b in combinations(q,2))];print(via,'entry triangles',tri)
    bad={k:[set(q) for q in combinations(sorted(V-F),k) if all(b not in g[a] for a,b in combinations(q,2))] for k in range(1,5)}
    for ids in combinations_with_replacement(range(len(pool)),4):
        rs=[set(pool[i]) for i in ids];
        if any(any(q<=set.intersection(*(V-r for r in group)) for q in bad[5-k]) for k in range(1,5) for group in combinations(rs,k)):continue
        h=[s.copy() for s in g]+rs
        for j,r in enumerate(rs,24):
            for v in r:h[v].add(j)
        clauses=old.copy()
        for k in range(1,5):
            for new in combinations(range(24,28),k):
                for c in ([False,True] if k==1 else [False]):
                    eligible=set.intersection(*(rs[i-24] if c else V-rs[i-24] for i in new));
                    for q in combinations(sorted(eligible),4-k):
                        if all((b in g[a])==c for a,b in combinations(q,2)):clauses.append([(i+1)*(-1 if c else 1) for i in q+new])
        with Solver(name='cadical195',bootstrap_with=clauses) as sol:
            if not sol.solve():stats['no extension']+=1;continue
            for n in range(11):
                ok=[];simple=[];undecided=[]
                for cut in combinations(sorted(F),n):
                    if any(set(cut).isdisjoint(q) for q in tri):continue
                    assumptions=[-(i+1) if i in cut else i+1 for i in F];z=unit_close(clauses,assumptions);sat=sol.solve(assumptions=assumptions)
                    if z is None:assert not sat;cuttest['unit rejection']+=1
                    else:
                        ds=[b for b in [False,True] if default_ok(clauses,z,b)]
                        if ds:assert sat;simple.append(cut);cuttest['uniform default works']+=1
                        else:undecided.append(cut);cuttest['unresolved',sat]+=1
                    if sat:
                        ok.append(cut);r={i-1 for i in sol.get_model() if i>0};assert all(any((abs(z)-1 in r)==(z>0) for z in cl) for cl in clauses)
                        if example is None:example=ids,cut,sorted(r),[pool[i] for i in ids]
                if ok:
                    stats[n]+=1;cuts.update(ok);batchtest[len(ok),bool(simple)]+=1
                    wins=set();one=set();sole=set();easy=set()
                    for cut in ok:
                        assumptions=[-(i+1) if i in cut else i+1 for i in F]
                        for mask in range(1,16):
                            test=assumptions+[(25+i)*(1 if mask>>i&1 else -1) for i in range(4)]
                            if mask.bit_count()==1 and sol.solve(assumptions=test):sole.add(mask.bit_length()-1)
                            z=unit_close(clauses,test)
                            if z is not None and any(default_ok(clauses,z,b) for b in (False,True)):
                                wins.add(cut)
                                if mask.bit_count()==1:one.add(cut);easy.add(mask.bit_length()-1)
                    assert sole==easy;roles[len(sole),len(easy)]+=1
                    for i in range(4):
                        sources=tuple(sorted(u for u in F if F|g[u]==rs[i]));appears[sources]+=1;selected[sources]+=i in sole
                    deg=[len(r) for r in rs];triangles=[sum(all(b in g[a] for a,b in combinations(q,2)) for q in combinations(sorted(r),3)) for r in rs]
                    for name,values in [('degree',deg),('triangles',triangles)]:
                        for word,extreme in [('min',min),('max',max)]:
                            chosen={i for i,v in enumerate(values) if v==extreme(values)};predict[name,word,'all admissible']+=chosen<=sole;predict[name,word,'one admissible']+=bool(chosen&sole)
                    if len(sole)==1:examples.setdefault('unique',(ids,sorted(sole),deg,triangles,rs))
                    splitstats['minimum cuts certified']+=len(wins);splitstats['quartets certified']+=bool(wins);splitstats['quartets certified with one first']+=bool(one);break
    print('copy source: admitted / appearances',[(s,selected[s],appears[s]) for s in sorted(appears)]);print('sole choice counts (exact,uniform finish)',roles,'old roles',predict,'unique example',examples);print('after fixing the four batch links',splitstats);print('propagation vs exact through minimum',cuttest,'(number of minimum cuts, any uniform finish)',batchtest)
    print('quartets by minimum release',stats,'minimum cuts by number of quartets',cuts,'witness',example,flush=True)
