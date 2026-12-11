"""Two four-site sets that exclude equal signs on S/gN and N/gN."""
from check_no_left_pivot_changes import problem,edge,index,refute,combinations,NS,u,v


def check():
    w=edge('S','gN');p=edge('N','gN');t,cs=problem([v])
    assert refute(cs+[(-index(edge('N','gS')),)])
    assert all(t[edge(x,y)]==1 for x,y in [('S','N'),('S','gS'),('gS','gN')])
    # If w is negative, prove gN/dP negative by assuming the opposite.
    facts={e:z for e,z in t.items() if z};facts[w]=2;facts[edge('gN','dP')]=1
    for q,out in [('P S gN dQ','gN dQ'),('P dP tP tQ','dP tP'),
                  ('gN dP dQ tQ','gN tQ'),('Q S gN tQ','Q tQ'),
                  ('P Q dP tQ','Q dP'),('P Q tP tQ','Q tP'),('Q S dP tP','')]:
        es={edge(x,y) for x,y in combinations(q.split(),2)};missing=es-facts.keys()
        assert missing==({edge(*out.split())} if out else set())
        known={facts[e] for e in es-missing};assert len(known)==1
        if missing:facts[missing.pop()]=3-known.pop()
    t,cs=problem([u,v]);assert refute(cs+[(-index(w),),(index(edge('N','dP')),)])
    assert all(t[edge('R',x)]==2 for x in ('N','gN','dP'))
    assert all(not refute(cs+[(s*index(w),),(-s*index(p),)]) for s in (1,-1))
    print('Equal positive signs fail on S,N,gS,gN; equal negative signs fail on R,N,gN,dP.')

if __name__=='__main__':check()
