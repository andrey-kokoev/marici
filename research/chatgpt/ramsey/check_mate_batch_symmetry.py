"""All maps between the fitting batches that preserve the base and fix 14."""
from check_both_mate_maxima import initial_pair,two_arm_step,run,pivot,wire_footprints

p,_=two_arm_step(initial_pair());_,m,_=run(p,(0,1),(3,5));V=set(range(14));g=[{j for j in V if i!=j and m[tuple(sorted((i,j)))]} for i in range(14)];p=pivot(g);H=V-{p}-g[p];orig=[{i for i in V if m[i,j]} for j in (14,15,16)]
def batch(a,b):return wire_footprints(g,[orig[0],orig[1]-H|a,orig[2]-H|b],(4,5))[0]
A=batch({8,11,12},{5,7,8,9,11});B=batch({7,8,9,11,12},{5,7,9});parts=[V,{14},{15,16}]
def sig(G,i):return tuple(len(G[i]&s) for s in parts)
D={i:{j for j in s if sig(A,i)==sig(B,j)} for s in parts for i in s}
def visit(ds,f):
    if not ds:
        assert all({f[v] for v in A[i]}==B[f[i]] for i in f);yield f;return
    i=min(ds,key=lambda k:len(ds[k]))
    for j in ds[i]:yield from visit({k:{v for v in d if v!=j and ((v in B[j])==(k in A[i]))} for k,d in ds.items() if k!=i},{**f,i:j})
fs=list(visit(D,{}));print('maps:',len(fs))
for f in fs:
    print('images:',[f[i] for i in range(17)],'seed:',sorted(f[i] for i in range(5)),'square stage:',sorted(f[i] for i in range(8)),'tip:',f[12]);
