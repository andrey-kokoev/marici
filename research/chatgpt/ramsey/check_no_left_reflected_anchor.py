"""Verify the reflected-anchor deduction and check which premises need the last site."""
from check_no_left_reflected_matching import data,combinations,pivot,Solver

def forced(ns,t,e,omit=()):
    ids={h:j for j,h in enumerate(t,1)};cs=[[ids[h]*(3-2*b)] for h,b in t.items() if h!=pivot and b and h[1] in ns]
    for q in combinations(ns,4):
        if q in omit:continue
        vs=[ids[h] for h in combinations(q,2) if h!=pivot];cs.extend((vs,[-v for v in vs]))
    with Solver(name='g4',bootstrap_with=cs) as s:
        assert s.solve();return not s.solve(assumptions=[-ids[e]])

def run():
    for i,(ns,raw) in enumerate(data()):
        if raw[1,11]!=2:continue
        t=raw.copy();h,=[x for x in (5,10) if t[4,x]==2];omit=((2,11,16,17),(0,11,14,17));t[11,17]=t[14,17]=0
        for edge in ((1,15),(9,16)):
            assert forced(ns,t,edge,omit);assert forced([x for x in ns if x<=16],raw,edge)==(i==6)
        t[1,15]=t[9,16]=1
        def force(q,e,b):
            assert all(t[x]==3-b for x in combinations(sorted(q),2) if x not in (pivot,e));t[e]=b
        force((0,1,15,16),(1,16),2);force((1,3,11,16),(11,16),1)
        force((h,9,11,16),tuple(sorted((h,16))),2);force((2,4,h,16),(2,16),1)
        # R/T negative would make both gP/T and dN/T positive.
        trial=t.copy();t[2,17]=2;force((0,2,5,17),(5,17),1);force((0,2,14,17),(14,17),1);assert all(t[e]==1 for e in combinations((3,5,14,17),2));t=trial;t[2,17]=1
        force((2,11,16,17),(11,17),2);print(i,'helper',h)
if __name__=='__main__':run()
