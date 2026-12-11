"""Parent-derived finite-horizon transition kernel: mutually negative new labels, stay moves.
A clause (B,b) permits at most b subsequent letters in named support set B.
Weights are cardinalities of blocks of the support alphabet, not counts of constraint marks.
"""
from collections import Counter,defaultdict
from functools import reduce
from ramsey_three_cover_levels import parents,rows


def normalize(cs,r):
    live={(B,b) for B,b in cs if B and b<r}
    forbidden=reduce(int.__or__,(B for B,b in live if b==0),0)
    pos={(B&~forbidden,b) for B,b in live if b>0 and B&~forbidden}
    out={(B,b) for B,b in pos if not any((D,c)!=(B,b) and B&D==B and c<=b for D,c in pos)}
    if forbidden:out.add((forbidden,0))
    return tuple(sorted(out))


def transitions(state,r,alphabet):
    # Partition the alphabet by live memberships, not histories.
    blocks=[(alphabet,())]
    for B,b in state:
        blocks=[(m,z+((B,b-bit),)) for a,z in blocks for bit,m in [(0,a&~B),(1,a&B)] if m and b>=bit]
    targets=defaultdict(int)
    for m,cs in blocks:targets[normalize(cs,r-1)]|=m
    return targets


def run(g,h):
    a,R=rows(g);I=[s for s,k in R if not k];alphabet=(1<<len(I))-1
    cs=[(sum(1<<i for i,s in enumerate(I) if not s&x),a-x.bit_count()) for x,_ in R]
    d=Counter({normalize(cs,h):1});freq=None;log=[]
    for r in range(h,0,-1):
        nxt=Counter();arcs=0
        if r==1:freq=Counter()
        for state,w in d.items():
            K=transitions(state,r,alphabet);arcs+=len(K)
            if r==1:freq[reduce(int.__or__,K.values(),0)]+=w
            for t,m in K.items():nxt[t]+=w*m.bit_count()
        log.append((len(d),arcs,sum(d.values())));d=nxt
    return freq,sum(d.values()),log


def verify(g,h):
    # Direct labeled graph extensions. All new labels have negative mutual pairs.
    # Old part of a support is the entire new row. No source from the compiler.
    n=len(g);a,R=rows(g);I=[s for s,b in R if not b];ix={s:i for i,s in enumerate(I)};freq=Counter()
    def visit(graph,r):
        ind=[0]
        for i,row in enumerate(graph):ind += [s|(1<<i) for s in ind if not s&row]
        maxima=[s for s in ind if s.bit_count()==a]
        allowed=[s for s in I if all(s&x for x in maxima)]
        if r==1:freq[sum(1<<ix[s] for s in allowed)]+=1;return
        for s in allowed:visit(tuple(row|((s>>i&1)<<len(graph)) for i,row in enumerate(graph))+(s,),r-1)
    visit(g,h);return freq

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--horizon',type=int,choices=[3,4],required=True);h=p.parse_args().horizon
    cases=list(zip('AB',parents()))
    if h==4:cases.append(('two disjoint edges and two isolates',(2,1,8,4,0,0)))
    for name,g in cases:
        f,n,log=run(g,h);assert f==verify(g,h) and n==sum(m.bit_count()*w for m,w in f.items());print(name,'states/arcs/prefix mass',log,'finish classes',len(f),'total',n)
