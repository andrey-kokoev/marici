"""One finite-budget kernel. b=2 uses the named containment baseline; b=1 uses
only gain columns and weighted row types, b=0 only the increase histogram.
Ordering of anonymous coordinates is inherited (not an isomorphism test).
"""
from collections import Counter,defaultdict
from functools import lru_cache
from ramsey_double_stay_transport import build,signature
from ramsey_singleton_destination_gate import graph_code
from ramsey_gain_mask_transport import project,readout
from ramsey_stay_mask_bridge import key,subsets
from ramsey_gain_antichain import independent,extend
from ramsey_double_stay_incidence_classes import move


def bits(t):
    while t:
        z=t&-t;yield z;t-=z


def compact(x,sel):return sum(1<<j for j,b in enumerate(bits(sel)) if b&x)


def pack(A,w,v):return (2,v,tuple(w),tuple(sorted((u,key(c)) for u,c in A.items())))


def one(rows,masks,width):
    gs=sorted(t for t in rows if masks[t][0]);cols=[];p=Counter()
    for t in sorted(rows):
        d=sum(1<<j for j,z in enumerate(gs) if not t&z)
        row=(*masks[t],d)
        if row[0]:cols.append(row)
        else:p[row]+=1
    return (1,width,tuple(cols),key(p))


def direct(g,b):
    if not b:return (0,key(readout(g)[0]))
    if b==2:
        A,w=build(g,3);return pack(A,w,1<<len(g))
    I=independent(g);a=max(map(int.bit_count,I));W=[sorted(t for t in I if t.bit_count()==a-j) for j in (0,1)]
    return one(I,{s:tuple(sum(1<<i for i,t in enumerate(l) if not t&s) for l in W) for s in I},len(W[0]))


def inc2(A,w,s,v):
    # Child grade a+1-i = old grade a+1-i plus lifted missed grade a-i.
    r=signature(A[s],w);B={};width=[0,*w[:-1]]
    @lru_cache(None)
    def lift(m):return tuple(old|(compact(mask,sel)<<n) for old,mask,sel,n in zip((0,*m[:-1]),m,r,width))
    for u in A:
        h=Counter();d=Counter()
        for m,k in A[u].items():h[lift(m)]+=k
        if not s&u:
            for b in subsets(s):
                for m,k in A.get(u|b,{}).items():d[(0,*m[:-1])]+=(-1)**b.bit_count()*k
        assert min(d.values(),default=0)>=0;d=+d;B[u]=h+d
        if d:B[u|v]=d
    return pack(B,[n+t.bit_count() for n,t in zip(width,r)],v*2)


def kernel(state):
    b,*data=state;out=Counter()
    if b==0:
        H=dict(data[0]);return Counter_sum(((0,key(project(H,t))),n) for t,n in H.items())
    if b==2:
        v,w,k=data;A={u:dict(c) for u,c in k}
        for s in A:
            if signature(A[s],w)[0]:dest=inc2(A,w,s,v)
            else:
                _,q,p=signature(A[s],w);rows={}
                for t,row in A.items():
                    m,n,z=signature(row,w);rows[t]=(m|(compact(n,q)<<w[0]),n|(compact(z,p)<<w[1]))
                    if not t&s:rows[t|v]=m,n
                dest=one(rows,rows,w[0]+q.bit_count())
            out[dest]+=1
        return out
    width,G,pp=data;P=dict(pp)
    for i,(r,q,d) in enumerate(G):
        keep=sum(1<<j for j,(m,_,_) in enumerate(G) if m&r);new=[];p=Counter()
        for (m,n,z),v in [*((t,1) for t in G),*P.items()]:
            dis=compact(z,keep);u=compact(m,r);row=(u,m|(compact(n,q)<<width),dis)
            if u:new.append(row)
            else:p[row]+=v
            if z>>i&1:p[0,m,dis]+=v
        out[1,r.bit_count(),tuple(new),key(p)]+=1
    for (_,q,d),w in P.items():
        h=Counter()
        for (m,n,_),v in [*((t,1) for t in G),*P.items()]:
            t=m|(compact(n,q)<<width)
            if t:h[t]+=v
        for j,(m,_,_) in enumerate(G):
            if d>>j&1:h[m]+=1
        out[0,key(h)]+=w
    return out


def Counter_sum(pairs):
    out=Counter()
    for k,v in pairs:out[k]+=v
    return out


def check(depth=4):
    g=(0,4,2);start=direct(g,2);pop=Counter({start:1});raw=Counter({(g,2):1});named={(g,2):start}
    # Under the stay on the isolated vertex, interchanging the endpoints of the
    # edge exchanges both old maxima and both promoted singleton witnesses.
    h=extend(g,1);W=sorted(t for t in independent(h) if t.bit_count()==2);swap=(0,2,1,3)
    assert W==[3,5,10,12] and [move(t,swap) for t in W]==[5,3,12,10]
    assert direct(h,1) in kernel(start)
    for j in range(1,depth+1):
        nxt=Counter();ref=Counter();work=Counter();observed=defaultdict(list);kernels={};next_named={}
        for state,w in pop.items():
            k=kernels[state]=kernel(state);work[state[0],'destinations']+=len(k);work[state[0],'choices']+=sum(k.values());nxt.update({t:w*v for t,v in k.items()})
        for (h,b),w in raw.items():
            I=independent(h);a=max(map(int.bit_count,I));M=[t for t in I if t.bit_count()==a]
            outgoing=Counter()
            for s in I:
                c=b-int(not any(not t&s for t in M))
                if c>=0:
                    hc=extend(h,s);ref[hc,c]+=w;st=direct(hc,c);next_named[hc,c]=st;outgoing[st]+=1
            assert outgoing==kernels[named[h,b]]
        expected=Counter()
        for (h,b),w in ref.items():
            st=next_named[h,b];expected[st]+=w
            if b==1:observed[st].append(h)
        assert nxt==expected
        buckets=[[(st,w) for st,w in nxt.items() if st[0]==b] for b in (2,1,0)]
        merged=[st for st,hs in observed.items() if len(hs)>1 and len({graph_code(h) for h in hs})>1]
        print('depth',j,'(histories,states) at remaining budget 2,1,0',[(sum(w for _,w in z),len(z)) for z in buckets], 'weighted kernel cost on distinct sources',dict(work),'one-budget states merging nonisomorphic graphs',len(merged),flush=True)
        if j==depth:
            print('one-budget gain columns, passive type records, passive named choices across stored states',sum(len(st[2]) for st in observed),sum(len(st[3]) for st in observed),sum(sum(dict(st[3]).values()) for st in observed))
        pop=nxt;raw=ref;named=next_named

if __name__=='__main__':check()
