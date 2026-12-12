"""Test a proposed common eight of the frontier 13 and Paley 17, not a shared constructed prefix."""
from itertools import combinations
from pysat.solvers import Solver
from check_frontier_local_writes import write_step


def run(size=24, inspect=None, shared=tuple(range(8))):
    assert 22<=size<=24
    p={i:{(i+1)%5,(i-1)%5} for i in range(5)}
    for tag,k,n in [(None,4,8),(5,5,13)]:
        p,stats=write_step(p,(0,1),tag,k,n);assert not stats[-1]
    assert len(shared)==len(set(shared))==8 and set(shared)<=set(p) and shared[:2]==(0,1)
    order=shared+tuple(sorted(set(p)-set(shared)))
    p={i:{j for j,v in enumerate(order) if v in p[u]} for i,u in enumerate(order)}
    sq={i*i%17 for i in range(1,17)}
    def maps(a):
        if len(a)==8:yield a;return
        for v in range(17):
            if v not in a and all(((v-w)%17 in sq)==(j in p[len(a)]) for j,w in enumerate(a)):
                yield from maps(a+(v,))
    # The marked pair is a Y edge. Translation and square scaling take its images to 0,1.
    assert 1 in p[0]
    tested=0
    for a in maps((0,1)):
        tested+=1;peak=a+tuple(sorted(set(range(17))-set(a))); sites=tuple(range(8))+tuple(range(13,22))
        known={(i,j):j in p[i] for i,j in combinations(range(13),2)}
        for i,j in combinations(range(17),2):
            z=sites[i],sites[j];v=(peak[i]-peak[j])%17 in sq;assert known.get(z,v)==v;known[z]=v
        ids={z:i+1 for i,z in enumerate(combinations(range(size),2)) if z not in known}
        witnesses={}
        with Solver(name='g4') as s:
            for k,b in [(4,True),(5,False)]:
                for q in combinations(range(size),k):
                    zs=list(combinations(q,2))
                    if any(known.get(z,b)!=b for z in zs):continue
                    clause=tuple((-1 if b else 1)*ids[z] for z in zs if z in ids)
                    s.add_clause(clause)
                    if inspect: witnesses.setdefault(clause,(b,q))
            if s.solve():
                model=set(s.get_model());g={**known,**{z:i in model for z,i in ids.items()}}
                for k,b in [(4,True),(5,False)]:assert not any(all(g[z]==b for z in combinations(q,2)) for q in combinations(range(size),k))
                print('SAT; peak labels',peak,'Y rows',[sum(1<<j for j in range(size) if j!=i and g[tuple(sorted((i,j)))]) for i in range(size)]);return
            if inspect: inspect(a,ids,witnesses)
    print('UNSAT on all normalized embeddings:',tested) if tested else print('No induced embedding of this eight in the peak')

if __name__=='__main__':
    import sys
    run(int(sys.argv[1]) if len(sys.argv)>1 else 24, shared=tuple(map(int,sys.argv[2].split(','))) if len(sys.argv)>2 else tuple(range(8)))
