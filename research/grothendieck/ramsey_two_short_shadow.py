"""Two short and two long rows on a 21-edge core at 39 total edges.
Mark core degrees and short-row union, not the contact rows. A parity graph
per pair of rows encodes forced inequalities. Search no row colorings."""
from itertools import combinations
from collections import Counter
from ramsey_uniform_miss_rule import levels,parents

def subsets(V,k):return [sum(1<<i for i in s) for s in combinations(V,k)]
def ids(s):return [i for i in range(12) if s>>i&1]
def bipartite(A,sites):
 colors={}
 for s in sites:
    if s in colors:continue
    stack=[s];colors[s]=0
    while stack:
        i=stack.pop()
        for j in A[i]:
            if j in colors:
                if colors[j]==colors[i]:return False
            else:colors[j]=1-colors[i];stack.append(j)
 return True

def audit(g,advanced=False,examples=None):
 V=list(range(12));I=[s for s in range(1,4096) if all(not s&g[i] for i in ids(s))];d=[v.bit_count() for v in g];stat=Counter();passed=[]
 def check(W,L):
    short=ids(W);B=[4 if L>>i&1 else 5 for i in V];mult=[B[i]-d[i]-(W>>i&1) for i in V];
    if min(mult)<0 or max(mult)>2:return 'degree'
    one=[i for i in V if mult[i]==1];dbl=[i for i in V if mult[i]==2];A=[set() for i in V];T=[set() for i in V]
    def edge(A,i,j):A[i].add(j);A[j].add(i)
    for i,j in combinations(V,2):
        same=g[i]>>j&1;lim=0 if same else B[i]+B[j]-7-(g[i]&g[j]).bit_count()
        forced=max(0,mult[i]+mult[j]-2)
        if same and forced:return 'adjacent double'
        if advanced and forced>lim:return 'common partners'
        if same or advanced and forced==lim:
            if W>>i&1 and W>>j&1:edge(A,i,j)
            if mult[i]==mult[j]==1:edge(T,i,j)
    for s in I:
        a=s&W;onehit=[i for i in one if s>>i&1];doublehit=any(s>>i&1 for i in dbl);sa=min(2,a.bit_count());la=2 if doublehit else min(2,len(onehit));need=s.bit_count()-1
        if sa+la<need:return 'miss budget'
        if need-la==2 and a.bit_count()==2:edge(A,*ids(a))
        if need-sa==2 and not doublehit and len(onehit)==2:edge(T,*onehit)
    if advanced:
        for v in ids(L):
            vs=ids(g[v]&W)
            if len(vs)>2:return 'short partners share low pair'
            if len(vs)==2:edge(A,*vs)
    if not bipartite(A,short) or not bipartite(T,one):return 'odd cycle'
    if advanced:
        def labels(A,sites):
            lab={}
            for i in sites:
                if i not in lab:
                    lab[i]=i+1;stack=[i]
                    while stack:
                        v=stack.pop()
                        for u in A[v]:
                            if u not in lab:lab[u]=-lab[v];stack.append(u)
            return lab
        a=labels(A,short);t=labels(T,one)
        for s in I:
            sa=min(2,len({a[i] for i in short if s>>i&1}));la=2 if any(s>>i&1 for i in dbl) else min(2,len({t[i] for i in one if s>>i&1}))
            if sa+la<s.bit_count()-1:
                if examples is not None:examples.append((W,L,s,sa,la))
                return 'forced same color'
    return 'open'
 for W in subsets(V,6):
    if any(s.bit_count()==4 and not s&W for s in I):continue
    if not bipartite([ids(x&W) for x in g],ids(W)):continue
    for L in subsets(V,4):
        kind=check(W,L);stat[kind]+=1
        if kind=='open':passed.append((W,L))
 return stat,passed
if __name__=='__main__':
 for i,g in enumerate(parents(12,levels())):
    if sum(x.bit_count() for x in g)==42:
        for adv in (False,True):
            ex=[];s,p=audit(g,adv,ex);print(i,adv,s,p[:2],ex,flush=True)
