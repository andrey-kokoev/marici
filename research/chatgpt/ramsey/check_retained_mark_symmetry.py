"""Can the inherited stage sets distinguish the directed frame after the
square step? Count graph automorphisms that preserve exactly the listed sets."""
from check_cross_route_return import initial_pair,two_arm_step,run
p,arms=two_arm_step(initial_pair());print('arm contacts',arms);_,m,_=run(p,(0,1),(3,5))
def autos(n,sets):
    g=[{j for j in range(n) if j!=i and m[tuple(sorted((i,j)))]} for i in range(n)];sets=[set(range(n))]+sets
    sig=lambda i:tuple((i in s,len(g[i]&s)) for s in sets)
    def walk(d,f):
        if not d:yield f;return
        i=min(d,key=lambda i:len(d[i]));
        for j in d[i]:yield from walk({a:{b for b in x if b!=j and ((i in g[a])==(j in g[b]))} for a,x in d.items() if a!=i},{**f,i:j})
    return list(walk({i:{j for j in range(n) if sig(i)==sig(j)} for i in range(n)},{}))
for n in [8,13,14,16]:
    for name,sets in [('graph',[]),('square',[set(range(8))]),('seed+square',[set(range(5)),set(range(8))])]:
        fs=autos(n,sets);print(n,name,len(fs),'edge images',sorted({(f[0],f[1]) for f in fs}));
