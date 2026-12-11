"""Live input: positive adjacency and directed mark. None means no step.
No stage label, site-count dispatch, history stack or target graph in step().
A missing mark is valid only at origin or at the single unmarked birth.
"""
from itertools import combinations, permutations


def fork(g, domain, x, y):
    if y not in g[x]: return False
    steps={u for u in domain & g[x]-{y} if (domain & g[u] & g[y])-{x}}
    return any(a!=b for a in steps for b in steps)


def opened(g,a,b):
    path=[b]; prev=a
    while True:
        ns=g[path[-1]]-{prev,a}
        if not ns:return path
        if len(ns)!=1:return None
        z,=ns
        if z in path:return None
        prev=path[-1];path.append(z)


def grow(path):
    # Positions in the opened path, as in OpenedBoundaryBank.Prepare.
    d=list(range(len(path))); C=lambda i:2*i; S=lambda i:2*i+1
    bank={v:set() for i in d for v in (C(i),S(i))}
    def link(g,x,y):g[x].add(y);g[y].add(x)
    rim={i:{(i-1)%len(d),(i+1)%len(d)}-{i} for i in d}
    for i in d:
        if rim[i]:link(bank,C(i),S(i))
        for j in d[i+1:]:
            if j in rim[i]:link(bank,C(i),C(j))
            if (i%2==0 and j==i+1) or rim[i]&rim[j]:link(bank,S(i),S(j))
    def smooth(x):return {y for y in bank[x] if not fork(bank,set(bank),x,y)}
    root,tip=C(0),S(0); moving=tip in smooth(root);step={x:x for x in bank}
    if moving:
        prev,x=root,tip;step[root]=tip;seen={root}
        while x!=root:
            if x in seen:return None
            seen.add(x);n=smooth(x)-{prev}
            if len(n)!=1:return None
            y,=n;step[x]=y;prev,x=x,y
        if seen!=set(bank):return None
    # Output slots only. No slot names are read by either dispatcher.
    arm=lambda x:1+2*x;old=lambda x:2+2*x
    h={i:set() for i in [0]+[v for x in bank for v in (arm(x),old(x))]}
    for x in bank:
        link(h,0,arm(x))
        for y in bank:
            if y in bank[x]:link(h,arm(x),arm(y))
            elif x!=y:link(h,old(x),old(y))
            if y in (x,step[x],step[step[x]]) or fork(bank,set(bank),x,y):link(h,arm(x),old(y))
    return h,((0,arm(root)) if moving else (old(root),old(tip)))


def step(state,forward):
    g,m=state
    if m is None:
        if not g:return ({0:set()},None) if forward else None
        if any(x!=y for x in g for y in g):return None
        if not forward:return {},None
        x,=g;y=next(i for i in range(2) if i!=x)
        return {x:{y},y:{x}},(x,y)
    a,b=m
    if b not in g[a]:return None
    path=opened(g,a,b)
    if forward:return grow(path) if path is not None and set(path)==set(g)-{a} else None
    if path is not None and set(path)==set(g)-{a}:
        if g[b]-{a}:return {a:{b},b:{a}},m
        return {a:set()},None
    prevs={z for z in g[b] if fork(g,g[b],a,z)}
    if len(prevs)!=1:return None
    prev,=prevs;x=b;cut=[]
    while x not in cut:
        cut.append(x)
        if fork(g,g[a],b,x):
            h={i:g[i]&set(cut) for i in cut}
            if not all(h[v]=={cut[i-1],cut[(i+1)%len(cut)]} for i,v in enumerate(cut)):return None
            return h,(b,cut[1])
        candidates={z for z in g[x]&g[a]-{prev} if not fork(g,g[a],x,z)}
        if len(candidates)!=1:return None
        prev,x=x,candidates.pop()
    return None


def leg(state,f):
    out=[state]
    while (nxt:=step(out[-1],f)) is not None:
        assert nxt not in out
        out.append(nxt)
    return out


def same(s,t):
    g,m=s;h,n=t
    if s==t:return True
    if len(g)!=len(h) or (m is None)!=(n is None):return False
    # Only the small recovered predecessor needs renaming in this test.
    assert len(g)<=5
    for order in permutations(h):
        p=dict(zip(g,order))
        if (not m or tuple(map(p.get,m))==n) and all({p[j] for j in g[i]}==h[p[i]] for i in g):return True
    return False


if __name__=='__main__':
    from check_tip_bank_walk import red
    state=({},None);reference=None
    for _ in range(2):
        up=leg(state,True);down=leg(up[-1],False)
        assert [len(g) for g,m in up]==[0,1,2,5,17]
        assert len(up)==len(down) and all(same(s,t) for s,t in zip(up,reversed(down)))
        # Canonical output checked against the independent marked rim panel.
        g,m=up[-1];names=[1+4*i for i in range(4)]+[3+4*i for i in range(4)]
        names+= [x+1 for x in names]+[0]
        assert m==(names[16],names[0]) and all((names[j] in g[names[i]])==red(i,j) for i,j in combinations(range(17),2))
        # Repeat each decision on foreign labels in reversed storage order.
        for forward,states in ((True,up),(False,down)):
            for s in states:
                graph,mark=s;rename=lambda x:1009-13*x
                moved=({rename(x):set(map(rename,graph[x])) for x in reversed(list(graph))},
                       tuple(map(rename,mark)) if mark else None)
                got=step(moved,forward);want=step(s,forward)
                assert (got is None)==(want is None)
                if got is not None:assert same(got,want)
        if reference is not None:assert reference==up
        reference=up;state=down[-1]
        print([len(g) for g,m in up+down[1:]])
