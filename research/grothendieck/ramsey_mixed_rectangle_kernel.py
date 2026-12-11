"""A state forbids rectangles (J,B): not every slot in J may take a support in B.
The compiler handles arbitrary positive graph Q for the triangle-free, fixed-alpha slice.
The finite test uses a positive edge 0--1 and compares named assignments, not just counts.
"""
from collections import Counter, defaultdict
from itertools import combinations
from ramsey_three_cover_levels import parents,rows


def norm(rect):
    unary={};rest=set()
    for j,b in rect:
        if not b:continue
        if j.bit_count()==1:unary[j]=unary.get(j,0)|b
        else:rest.add((j,b))
    return tuple(sorted(set(unary.items())|rest))


def compile_state(g,q):
    a,R=rows(g);I=[s for s,gain in R if not gain];rect=[]
    h=len(q);alpha_masks=[j for j in range(1<<h) if all(not(j&q[i]) for i in range(h) if j>>i&1)]
    if any(j.bit_count()>a for j in alpha_masks) or any(q[i]&q[k] for i in range(h) for k in range(i) if q[i]>>k&1):return I,None
    for j in alpha_masks:
        size=a+1-j.bit_count()
        if j.bit_count()<2:continue # singletons already screened in I
        for x,_ in R:
            if x.bit_count()==size:rect.append((j,sum(1<<k for k,s in enumerate(I) if not s&x)))
    for i,k in combinations(range(h),2):
        if q[i]>>k&1:
            for v in range(len(g)):rect.append(((1<<i)|(1<<k),sum(1<<z for z,s in enumerate(I) if s>>v&1)))
    return I,norm(rect)


def links(st,i,length):
    bit=1<<i;out=defaultdict(list)
    for z in range(length):
        rem=[]
        for j,b in st:
            if not j&bit:rem.append((j,b))
            elif b>>z&1:
                if j==bit:break
                rem.append((j^bit,b))
        else:out[norm(rem)].append(z)
    return out


def solve(g,q,order):
    I,st=compile_state(g,q)
    if st is None:return 0,[],set()
    layer={st:1};tables=[];log=[]
    for i in order:
        nxt=Counter();tab={s:links(s,i,len(I)) for s in layer};log.append((len(layer),sum(layer.values())));tables.append(tab)
        for s,w in layer.items():
            for t,zs in tab[s].items():nxt[t]+=w*len(zs)
        layer=nxt
    # Verification only: expand the weighted transitions back to named assignments.
    seen=set();word=[0]*len(q)
    def visit(t,s):
        if t==len(q):seen.add(tuple(word));return
        for u,zs in tables[t][s].items():
            for z in zs:word[order[t]]=I[z];visit(t+1,u)
    visit(0,st);assert len(seen)==sum(layer.values());return len(seen),log,seen


def direct(g,q):
    a,_=rows(g);n=len(g);out=set()
    def visit(graph,word):
        t=len(word)
        if t==len(q):out.add(word);return
        ind=[0]
        for i,v in enumerate(graph):ind += [s|(1<<i) for s in ind if not s&v]
        mx=[s for s in ind if s.bit_count()==a]
        for s in ind:
            if s>>n!=q[t]&((1<<t)-1) or not all(s&x for x in mx):continue
            visit(tuple(v|((s>>i&1)<<len(graph)) for i,v in enumerate(graph))+(s,),word+(s% (1<<n),))
    visit(g,());return out

if __name__=='__main__':
    for g in parents():
        for q in [(2,1,0,0),(0,0,0,0)]:
            ref=direct(g,q)
            for order in [(0,1,2,3),(0,2,1,3)]:
                n,log,words=solve(g,q,order);assert words==ref;print('Q',q,'order',order,'states/mass',log,'finishes',n,flush=True)
