"""Prospective +4: partial ordered-pair refinement, followed by a direct witness check."""
from itertools import combinations,product
from collections import Counter
from ramsey34_directed_readout_growth import key as original
from ramsey_rooted_mark_orbits import key as corners

h=(1,-1,-2,2,3,-3,-4,4);V=range(8)
def run(key):
    E=list(combinations(V,2));K={e:key(h[e[0]],h[e[1]]) for e in E};old=sorted({K[e] for e in E if 7 not in e});new,=set(K.values())-set(old)
    obs=[(bad,q,[K[e] for e in combinations(q,2)]) for n,bad in [(3,1),(4,0)] for q in combinations(V,n)]
    parents=[];proof=[];truth=[];graphs=[]
    for bits in product((0,1),repeat=len(old)):
        d=dict(zip(old,bits))
        if any(all(d[v]==b for v in vs) for b,q,vs in obs if 7 not in q):continue
        # Open cell value 2; old diagonal 3, trial diagonal 4. Mark incidence with +4 at round zero.
        graphs.append({(i,j):(3+(i==7) if i==j else d.get(K[tuple(sorted((i,j)))],2),i==7,j==7) for i,j in product(V,repeat=2)})
        bans={0:[],1:[]}
        for b,q,vs in obs:
            if 7 not in q or any(d[v]!=b for v in vs if v!=new):continue
            for x in ([b] if new in vs else [0,1]):bans[x].append(tuple(h[i] for i in q))
        parents.append(bits);proof.append(bans)
    def hist(M):return tuple(sorted(Counter(M.values()).items()))
    profiles=[[hist(M) for M in graphs]]
    for _ in range(2):
        allids={};nxt=[]
        for M in graphs:
            out={}
            for i,j in product(V,repeat=2):
                s=(M[i,j],tuple(sorted(Counter((M[i,z],M[z,j]) for z in V).items())));out[i,j]=allids.setdefault(s,len(allids))
            nxt.append(out)
        graphs=nxt;profiles.append([hist(M) for M in graphs])
    # Label afterwards with full legality as an independent check on the partial certificate.
    for ix,bits in enumerate(parents):
        d=dict(zip(old,bits));allowed=[]
        for value in (0,1):
            d[new]=value
            if all(any(d[v]!=b for v in vs) for b,q,vs in obs):allowed.append(value)
        assert allowed==[v for v in (0,1) if not proof[ix][v]]
        truth.append(allowed)
    win,=[i for i,v in enumerate(truth) if v];print('parents',len(parents),'new',new,'surviving value',truth[win]);print('distinct profiles by round',[len(set(p)) for p in profiles],'size of survivor group',[p.count(p[win]) for p in profiles]);print('survivor bans',proof[win]);print('blocked before assigning either value',sum(bool(set(b[0])&set(b[1])) for b in proof));
    for ix,p in enumerate(parents):
        if ix!=win and profiles[0][ix]==profiles[0][win]:print('matched zero-round rejection', [vs[:1] for vs in proof[ix].values()]);break
    d=dict(zip(old,parents[win]));print('old 1-pairs',sum(d[K[e]] for e in E if 7 not in e),'trial spokes',[(h[i],d.get(K[i,7],'?')) for i in range(7)]);print('old-count / known-spoke-count histogram',Counter((sum(a[K[e]] for e in E if 7 not in e),sum(a.get(K[i,7],0) for i in range(7))) for bits in parents for a in [dict(zip(old,bits))]))

if __name__=='__main__':
    run(original);run(corners)
