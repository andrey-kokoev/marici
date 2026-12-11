"""Test rotation as a link rule. Only inspect profiles surviving the row checks.
Use local propagation and single-orbit contradictions, not a catalogue or full-graph solver.
"""
from itertools import combinations
from check_38_pair_rows import profiles,check,joint,paired

def rotation(s,edges,clauses,allowed,red,rows,*_,step=1):
    n=len(s); assert len(set(s))==n
    turn=[s.index((a&64)|((a<<1)&63)|((a>>5)&1)) for a in s]
    if step in ('axis','gap'):
        # Reflection on hexagon labels, with arm 6 fixed. Parity selects
        # an axis through two opposite labels or two opposite gaps.
        c=int(step=='gap');masks=[(a&64)|sum(1<<((c-i)%6) for i in range(6) if a>>i&1) for a in s]
        if set(masks)!=set(s):return ('support not preserved',red.bit_count())
        turn=[s.index(a) for a in masks];assert all(turn[turn[i]]==i for i in range(n))
    elif step=='individual':
        turn=list(range(n))
    else:
        once=turn[:]
        for _ in range(step-1):turn=[once[v] for v in turn]
    def k(i,j):return tuple(sorted((i,j)))
    orbit={};m=0
    for e in edges:
        if e in orbit:continue
        b=1<<m;m+=1
        while e not in orbit:
            orbit[e]=b;e=k(*(turn[v] for v in e))
    A=(1<<m)-1
    rb=bb=0
    for e,b in edges.items():
        if red&b:rb|=orbit[e]
        if not allowed&b:bb|=orbit[e]
    var=[orbit[e] for e in edges]; pos=set();neg=set()
    for c in clauses:
        p=0
        while c:
            b=c&-c;c^=b;p|=var[b.bit_length()-1]
        pos.add(p)
    for i,j,h in combinations(range(n),3):neg.add(orbit[i,j]|orbit[i,h]|orbit[j,h])
    tables=[]
    for i,d in enumerate(rows):
        touch=0
        for j in range(n):
            if i!=j:touch|=orbit[k(i,j)]
        opts=set()
        for r in d:
            yes=no=0
            for j in range(n):
                if i!=j:
                    if r>>j&1:yes|=orbit[k(i,j)]
                    else:no|=orbit[k(i,j)]
            if not yes&no:opts.add(yes)
        tables.append((touch,opts))
    empty=[i for i,(t,opts) in enumerate(tables) if not opts]
    def close(r,b):
        while not r&b:
            old=(r,b)
            for cs,need_red in [(pos,True),(neg,False)]:
                for c in cs:
                    if c&(r if need_red else b):continue
                    a=c&~(b if need_red else r)
                    if not a:return None
                    if not a&(a-1):
                        if need_red:r|=a
                        else:b|=a
            for t,opts in tables:
                union=0;inter=t;has=False
                for o in opts:
                    if o&b or t&r&~o:continue
                    union|=o;inter&=o;has=True
                if not has:return None
                r|=inter;b|=t&~union
            if (r,b)==old:return old
        return None
    state=close(rb,bb); direct=state;tests=0
    while state:
        r,b=state
        for h in range(m):
            z=1<<h
            if (r|b)&z:continue
            lo=close(r,b|z);hi=close(r|z,b);tests+=2
            if not lo or not hi:
                state=lo or hi;break
        else:break
    def fmt(x):return None if x is None else (x[0].bit_count(),x[1].bit_count(),(A&~(x[0]|x[1])).bit_count())
    return ('rotation',red.bit_count(),m,fmt(direct),tests,fmt(state),'initially empty local rows',empty)
if __name__=='__main__':
    import sys
    steps=[x if x in ('axis','gap','individual') else int(x) for x in sys.argv[1:]] or [1]
    def run(*args):
        for step in steps:print('step',step,rotation(*args,step=step),flush=True)
        return ('tested',)
    def record(s):
        check(s,lambda *a:joint(*a,on_stable=lambda *b:paired(*b,on_stable=run)))
    profiles(6,record)
