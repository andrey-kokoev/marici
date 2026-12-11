"""Compile a stay into a measured class state for the NEXT stay -> increases.
No named child containment index. Counts for second stays are aggregated before
producing any destination table. The independent reference builds named graphs.
"""
from collections import Counter,defaultdict
from functools import lru_cache
from ramsey_double_stay_transport import canonical_table,key,readout,subsets,extend
from ramsey_star_center_delta import families,PARENTS
from ramsey_singleton_destination_gate import graph_code


def move(t,p):
    out=0
    while t:
        v=t&-t;t-=v;out|=1<<p[v.bit_length()-1]
    return out


def stabilizer(g,s):
    n=len(g);nodes=0;out=[]
    cand=[[j for j in range(n) if g[i].bit_count()==g[j].bit_count() and ((s>>i)^(s>>j))&1==0] for i in range(n)]
    order=sorted(range(n),key=lambda i:len(cand[i]));p={}
    def visit(used):
        nonlocal nodes
        nodes+=1
        if len(p)==n:out.append(tuple(p[i] for i in range(n)));return
        i=order[len(p)]
        for j in cand[i]:
            if j not in used and all((g[i]>>k&1)==(g[j]>>l&1) for k,l in p.items()):
                p[i]=j;visit(used|{j});del p[i]
    visit(set());return out,nodes


def compile_state(g,I,s):
    a=max(map(int.bit_count,I)); W=[sorted(t for t in I if t.bit_count()==a-i) for i in range(3)]
    def masks(t,ws):return sum(1<<i for i,w in enumerate(ws) if not t&w)
    M,N,P=W;promN=[w for w in N if not w&s];promP=[w for w in P if not w&s]
    G,nodes=stabilizer(g,s);assert tuple(range(len(g))) in G
    orbit={};frame={}
    for t in sorted(I):
        if t in frame:continue
        images={move(t,p):j for j,p in enumerate(G)};orbit[t]=len(images)
        frame.update({u:(t,j) for u,j in images.items()})
    perms=[tuple(M.index(move(w,p)) for w in M)+tuple(len(M)+promN.index(move(w,p)) for w in promN) for p in G]
    # C on representative subsets only, specialized to rows that can gain next.
    C=defaultdict(Counter);base=Counter();role={};visits=0
    for t in I:
        m=masks(t,M);n=masks(t,N);x=m|(masks(t,promN)<<len(M));y=n|(masks(t,promP)<<len(N));base[x,y]+=1
        if not t&s:base[m,n]+=1
        if t in orbit:role[t]=(x,y,m,n)
        if not x:continue
        for u in subsets(t):
            visits+=1
            if u in orbit:C[u][x,m]+=1
    probes=adds=0
    @lru_cache(None)
    def dis(u):
        nonlocal probes,adds
        mult=Counter()
        for b in subsets(u):
            probes+=1
            if b not in frame:continue
            rep,j=frame[b]
            if rep in C:mult[rep,j]+=(-1)**b.bit_count()
        both=Counter()
        for (rep,j),k in mult.items():
            if not k:continue
            for (x,m),v in C[rep].items():
                both[move(x,perms[j]),move(m,perms[j])]+=k*v;adds+=1
        assert min(both.values(),default=0)>=0
        return +both
    classes=Counter();vectors={};origins=defaultdict(list);v=1<<len(g); reps=0
    for u,w in orbit.items():
        x,y,m,n=role[u]
        for old,lower,flag in [(x,y,0),(m,n,1)]:
            if old or (flag and u&s):continue
            d=Counter()
            for (h,_),k in dis(u).items():d[h]+=k
            if not flag:
                for (_,h),k in dis(s|u).items():
                    if h:d[h]+=k
            dk=key(d);sig=lower,vectors.setdefault(dk,dk);classes[sig]+=w;origins[sig].append(u|flag*v);reps+=1
    stats=dict(group=len(G),dfs=nodes,parent_orbits=len(orbit),subset_keys=len(C),subset_entries=sum(map(len,C.values())),precompute_visits=visits,subset_probes=probes,adds=adds,queries=dis.cache_info().currsize,stay_orbits=reps,compiled_classes=len(classes),base_entries=len(base),dis_vectors=len(vectors),dis_vector_entries=sum(map(len,vectors)),promoted_maxima=len(promN))
    return (base,len(M)+len(promN),classes),stats,origins


def advance(state):
    base,n,classes=state;out=Counter();dest={}
    for (q,dist),weight in classes.items():
        bits=[1<<j for j in range(q.bit_length()) if q>>j&1];H=Counter(dict(dist))
        for (m,t),v in base.items():
            h=m|(sum(1<<i for i,b in enumerate(bits) if b&t)<<n)
            if h:H[h]+=v
        k=canonical_table(key(H));out[k]+=weight;dest[q,dist]=k
    return out,dest


def check_pair(g,I,pair):
    answers=[];maps=[]
    for s in pair:
        state,stats,origins=compile_state(g,I,s);ans,dest=advance(state)
        # Independent reference and test for mergers beyond full child symmetry.
        h=extend(g,s);_,choices=readout(h);r={t:canonical_table(key(readout(extend(h,t))[0])) for t,m in choices.items() if not m};assert ans==Counter(r.values());witness=None
        for sig,ts in origins.items():
            assert all(r[t]==dest[sig] for t in ts)
            if witness or len(ts)<2:continue
            k=graph_code(extend(h,ts[0]))
            for t in ts[1:]:
                if k!=graph_code(extend(h,t)):
                    u0,u1=ts[0],t
                    witness=(u0,u1,len(readout(extend(h,u0))[1]),len(readout(extend(h,u1))[1]),sum(w for _,w in dest[sig]))
                    break
        print(s,stats,'stays/classes',sum(ans.values()),len(ans),'nonisomorphic merge',witness,flush=True);answers.append(ans);maps.append(r)
    a,b=answers;c=a.keys()&b.keys();p,q=maps;extra=Counter(p[t] for t in p.keys()-q.keys());print('shared classes/weights',len(c),sum(a[k] for k in c),sum(b[k] for k in c),'extra classes/weights',len(extra),sum(extra.values()),'extra to shared',sum(extra[k] for k in c))

    print('common scalar destination totals',len({sum(w for _,w in k) for k in a}&{sum(w for _,w in k) for k in b}))
    print('second-support overlap: same destination, changed destination, only first/second',sum(p[t]==q[t] for t in p.keys()&q.keys()),sum(p[t]!=q[t] for t in p.keys()&q.keys()),len(p.keys()-q.keys()),len(q.keys()-p.keys()))


def main():
    g,I,M,_=families(PARENTS[0],9,(2,32,34));a=next(iter(M)).bit_count()
    near={t for t in I if t.bit_count()==a-1}
    promoted=[{t for t in near if not t&s} for s in (516,524)]
    assert promoted[0]==promoted[1] and len(promoted[0])==4
    for s in (516,524):
        G,_=stabilizer(g,s)
        print('witnesses moved by stabilizer elements (old,promoted)',s,[(sum(move(t,p)!=t for t in M),sum(move(t,p)!=t for t in promoted[0])) for p in G])
    for pair in ((1536,3584),(516,524)):check_pair(g,I,pair)

if __name__=='__main__':main()
