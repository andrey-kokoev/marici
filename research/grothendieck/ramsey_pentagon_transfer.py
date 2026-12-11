"""Independent odd-cycle test of the pentagon anchor at independence bound five."""
from itertools import combinations
from ramsey_first_nonzero_boundary import canonical,cycle,induced,no_pentagon_band,supports
from ramsey_gain_antichain import independent,extend


def branches(seed,cap):
    gs={canonical(cycle(seed))};sizes=[len(gs)];last=gs
    while gs:
        last=gs;kids=set()
        for g in gs:
            n=len(g);I=independent(g);tests=[t for t in I if t.bit_count()==cap]
            # Endpoints of a simple three-edge path cannot both see the new vertex.
            bad={1<<i|1<<j for i,j in combinations(range(n),2) if any(g[u]&g[j]&~(1<<i) for u in range(n) if u!=j and g[i]>>u&1)}
            for s in I:
                if any(p&s==p for p in bad) or any(not t&s for t in tests):continue
                kids.add(canonical(extend(g,s)))
        gs=kids;sizes.append(len(gs))
    return sizes,last


def main():
    assert no_pentagon_band(7)==[1,15,141,0] and no_pentagon_band(9)==[1,0]
    expected={7:[1,3,21,92,277,9,0],9:[1,5,33,3,0],11:[1,0]};terminal=set()
    for s in (7,9,11):
        sizes,last=branches(s,5);assert sizes==expected[s];print('fixed C'+str(s),sizes,flush=True)
        if len(next(iter(last)))==12:terminal.update(last)
    def pentagon(g):return any(all(x.bit_count()==2 for x in induced(g,vs)) for vs in combinations(range(len(g)),5))
    ladder=tuple(x|(1<<((i+6)%12)) for i,x in enumerate(cycle(12)));assert canonical(ladder) in terminal and not pentagon(ladder) and max(map(int.bit_count,independent(ladder)))==5
    assert len(terminal)==9;count=0
    for g in terminal:
        assert not pentagon(g)
        for s in supports(g):assert pentagon(extend(g,s));count+=1
    assert count==31;print('terminal 12-label classes, legal attachments all creating pentagons:',len(terminal),count)

if __name__=='__main__':main()
