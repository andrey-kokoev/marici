"""Does a local contribution type define a transition class after the interface closes?
Compare completed histories (not witness multiplicities), first matching a strengthened
source readout. Destination invariant: total number of legal next rows, all grades.
"""
from collections import Counter,defaultdict
from itertools import combinations,combinations_with_replacement,permutations,product
from functools import lru_cache
from ramsey_stay_sandwich import minimal,PARENTS,independent
from ramsey_gain_antichain import extend
from ramsey_stay_sandwich_transfer import canonical

LINEAR={}


def run(g):
    I=independent(g);n=len(g);M=[t for t in I if t.bit_count()==4];T=[t for t in I if t.bit_count()==3];Y=[t for t in I if t.bit_count()==2];rows=[s for s in I if all(s&t for t in M)];sources={};checked=set();nchecks=0;byinterface={};firstdiff=None;atotal=common=bad=0;byrepaired={};repaired_bad=0
    autos=[p for p in permutations(range(n)) if all(g[i].bit_count()==g[p[i]].bit_count() for i in range(n)) and all((g[i]>>j&1)==(g[p[i]]>>p[j]&1) for i,j in combinations(range(n),2))];origins=defaultdict(set);linfail=None
    def pairorbit(x,y):return min(tuple(sum(1<<p[i] for i in range(n) if t>>i&1) for t in (x,y)) for p in autos)
    @lru_cache(None)
    def moves(s,ts):
        h=extend(g,s)
        for t in ts:h=extend(h,t)
        L=independent(h);alpha=max(t.bit_count() for t in L);assert alpha==6;M=[t for t in L if t.bit_count()==alpha]
        tagged=[(v,v.bit_count(),int(any(not v&t for t in M))) for v in L];return tagged,tuple(sorted(Counter((d,b) for v,d,b in tagged).items()))
    @lru_cache(None)
    def dest(s,ts):
        L,_=moves(s,ts);h=extend(g,s)
        for t in ts:h=extend(h,t)
        @lru_cache(None)
        def free(m):
            if not m:return 1
            v=m&-m;return free(m^v)+free(m&~(v|h[v.bit_length()-1]))
        full=(1<<len(h))-1
        return Counter((d,b,len(L)+free(full^v)) for v,d,b in L)
    for x,y in product(T,Y):
        D=((1<<n)-1)^(x|y);outer=minimal(z&D for z in M);msg=defaultdict(list)
        for s in rows:
            if s&y:continue
            sig=minimal(outer+tuple(t&D for t in T if not t&s))
            if 0 not in sig:msg[sig].append(s)
        if not msg:continue
        A=[u for u in I if not u&~D];sites=[i for i in range(n) if D>>i&1]
        # Canonicalize the interface incl. ALL incoming multiplicities by degree; keep all minimizing frames.
        choices=[]
        for p in permutations(sites):
            mv=lambda t:sum(1<<i for i,j in enumerate(p) if t>>j&1)
            enc=lambda z:tuple(sorted(map(mv,z)))
            key=(tuple(mv(g[v]) for v in p),enc(outer),tuple(sorted((enc(z),tuple(sorted(v.bit_count() for v in S))) for z,S in msg.items())))
            choices.append((key,p))
        shape=min(k for k,_ in choices);frames=[p for k,p in choices if k==shape]
        aggregate=Counter();pieces=0;submass=defaultdict(Counter);subcount=Counter()
        for ts in combinations_with_replacement(A,3):
            for sig,S in msg.items():
                if not all(sum(bool(t&z) for t in ts)>=2 for z in sig):continue
                for s in S:
                    w=1 if ts[0]==ts[2] else 3 if ts[0]==ts[1] or ts[1]==ts[2] else 6
                    pieces+=w
                    subcount[sig,s]+=w
                    for tag,num in dest(s,ts).items():aggregate[tag]+=w*num;submass[sig,s][tag]+=w*num
                    # Carry chosen row's surviving trace as well; arm permutations only reorder whole arms.
                    def encode(p):
                        mv=lambda t:sum(1<<i for i,j in enumerate(p) if t>>j&1)
                        return tuple(sorted(map(mv,ts))),tuple(sorted(map(mv,sig))),mv(s)
                    view=min(map(encode,frames));_,profile=moves(s,ts);key=shape,view,s.bit_count(),profile
                    old=sources.setdefault(key,(x,y,s,ts));X,Y0,S0,ts0=old
                    if (s,ts)==(S0,ts0):continue
                    cmp=(s,ts,S0,ts0)
                    if cmp in checked:continue
                    checked.add(cmp);nchecks+=1
                    c1=dest(S0,ts0);c2=dest(s,ts);difference=sorted(k for k in c1|c2 if c1[k]!=c2[k]);
                    if difference:
                        k=difference[0];print('source',old,(x,y,s,ts),'moves',sum(dict(profile).values()),'next degree/gain mass',dict(profile)[k[:2]],'destination (degree,gain,following total)',k,c1[k],c2[k],flush=True)
                        for S1,ts1,ct in [(S0,ts0,c1),(s,ts,c2)]:
                            h=extend(g,S1)
                            for t in ts1:h=extend(h,t)
                            L=independent(h);exact=Counter()
                            for v in L:
                                L2=independent(extend(h,v));b=max(w.bit_count() for w in L2)-6
                                exact[v.bit_count(),b,len(L2)]+=1
                            assert exact==ct
                        return True
        if pieces:
            atotal+=1;origins[shape].add(pairorbit(x,y))
            for (sig,s),table in submass.items():
                lk=canonical(g,D,sig,()),s.bit_count();record=(g,x,y,s,subcount[sig,s],table);oldlin=LINEAR.setdefault(lk,record)
                assert oldlin[-2]==record[-2]
                if oldlin[-1]!=table and (linfail is None or (oldlin[0]!=g and not linfail[0])):
                    # Choose a destination showing a split within the SAME immediate bin if possible.
                    def totalbin(t,d,b):return sum(w for (dd,bb,_),w in t.items() if (dd,bb)==(d,b))
                    ks=[k for k in sorted(table|oldlin[-1]) if table[k]!=oldlin[-1][k]];k=min(ks,key=lambda k:(totalbin(table,*k[:2])!=totalbin(oldlin[-1],*k[:2]),k));linfail=(oldlin[0]!=g,oldlin[1:-1],record[1:-1],k,oldlin[-1][k],table[k],totalbin(oldlin[-1],*k[:2]),totalbin(table,*k[:2]))
            old=byinterface.setdefault(shape,(x,y,pieces,aggregate));assert old[2]==pieces
            if old[:2]!=(x,y):common+=1
            if old[-1]!=aggregate:
                bad+=1
                if firstdiff is None:
                    diff=next(k for k in sorted(old[-1]|aggregate) if old[-1][k]!=aggregate[k]);firstdiff=(old[:3],(x,y,pieces),diff,old[-1][diff],aggregate[diff],sum(old[-1].values()),sum(aggregate.values()))
            bins=Counter()
            for (d,b,_),val in aggregate.items():bins[d,b]+=val
            repaired=shape,tuple(sorted(bins.items()));repaired_bad+=byrepaired.setdefault(repaired,aggregate)!=aggregate
    print('whole classes spanning more than one parent witness orbit',sum(len(v)>1 for v in origins.values()),'linear component witness',linfail,flush=True)
    print('whole interface comparisons: positive, duplicates, different, repaired different',atotal,common,bad,repaired_bad,'first',firstdiff,flush=True)
    print('no refined collision; compared',nchecks,'distinct completed boards',moves.cache_info().currsize,'classes',len(sources),flush=True);return False

def replay_cross():
    # Independent named graph construction for the separating empty-row bin.
    keys=[]
    for g,(x,y,s),want in zip(PARENTS,[(28,20,9),(69,68,17)],[0,3]):
        I=independent(g);D=255^(x|y);M=[t for t in I if t.bit_count()==4];T=[t for t in I if t.bit_count()==3];sig=minimal(tuple(t&D for t in M)+tuple(t&D for t in T if not t&s));keys.append((canonical(g,D,sig,()),s.bit_count()));ok=hit=0
        for ts in product([t for t in I if not t&~D],repeat=3):
            if not all(sum(bool(t&z) for t in ts)>=2 for z in sig):continue
            h=extend(g,s)
            for t in ts:h=extend(h,t)
            before=independent(h);after=independent(extend(h,0));assert max(t.bit_count() for t in after)==1+max(t.bit_count() for t in before)
            ok+=1;hit+=len(after)==404
        assert (ok,hit)==(136,want)
    assert keys[0]==keys[1]

if __name__=='__main__':
    replay_cross()
    for label,g in zip('AB',PARENTS):print(label,flush=True);run(g)
