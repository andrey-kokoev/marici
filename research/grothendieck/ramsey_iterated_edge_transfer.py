"""Check the two-edge state collision and the connected loss-depth examples.
Run: python research/grothendieck/ramsey_iterated_edge_transfer.py
The witnesses are fixed; no catalogue, eight-cover coefficients or search needed.
"""
from collections import Counter
from ramsey_native_finish import independent_sets


def graph(n, edges):
    g=[0]*n
    for u,v in edges:
        g[u]|=1<<v; g[v]|=1<<u
    return tuple(g)


def extend(g,x,y):
    n=len(g)
    assert not x&y and all(not (z>>v&1 and z&row) for z in (x,y) for v,row in enumerate(g))
    return tuple(row|((x>>i&1)<<n)|((y>>i&1)<<(n+1)) for i,row in enumerate(g))+(x|1<<(n+1),y|1<<n)


def families(g):
    ind=independent_sets(g)
    a=max(x.bit_count() for x in ind)
    maxima=[x for x in ind if x.bit_count()==a]
    return a,ind,[x for x in ind if all(x&m for m in maxima)]


def pairs(family):
    row=Counter()
    for x in family:row[x.bit_count()]+=sum(not x&y for y in family)
    return row


def collision():
    descriptions=['ac ad be bf cg ch dg dh eg eh fg fh','ab ag bh ce cf cg de df dg eh fh gh']
    second=[]
    for desc in descriptions:
        g=graph(8,[(ord(u)-97,ord(v)-97) for u,v in desc.split()])
        a,i,j=families(g)
        assert a==4 and sorted(r.bit_count() for r in g)==[2,2,3,3,3,3,4,4]
        assert [pairs(i)[e] for e in range(5)]==[37,218,332,174,32]
        assert [pairs(j)[e] for e in range(5)]==[0,0,12,6,0]
        # First arm has size 1, so no first pair can be a pair of blockers.
        # Each extension has cover shift 1. Count the following shift-2 pairs
        # with first arm size 1, i.e. second root degree two as well.
        score=0; count=0
        for x in i:
            if x.bit_count()!=1:continue
            for y in i:
                if x&y:continue
                a1,_,j1=families(extend(g,x,y));assert a1==a+1
                score+=pairs(j1)[1];count+=1
        assert count==218
        second.append(score)
    assert second==[12638,12644]
    return second


def losses(g):
    # h(S)=alpha(g)-alpha(g-S); direct induced-subgraph DP for every S.
    m=(1<<len(g))-1
    ranks=[0]*(m+1)
    for s in range(1,m+1):
        v=s&-s;r=s^v
        ranks[s]=max(ranks[r],1+ranks[r&~g[v.bit_length()-1]])
    return [ranks[m]-ranks[m^s] for s in range(m+1)]


def check_identity(g,x,y):
    h=losses(g);n=len(g);r=1<<n;v=r<<1
    gain=max(0,1-h[x],1-h[y]);g1=extend(g,x,y)
    for s,value in enumerate(losses(g1)):
        t=s&(r-1);options=[h[t]]
        if not s&r:options.append(h[t|x]-1)
        if not s&v:options.append(h[t|y]-1)
        assert value==gain+min(options)
    return g1


def depth(m):
    # Each source path has a center c and leaves a,b. Bridges run from a
    # center to the next path's leaf, so all leaves can still be taken.
    edges=[(3*i,3*i+j) for i in range(m) for j in (1,2)]
    edges.extend((3*i,3*i+4) for i in range(m-1))
    g=graph(3*m,edges)
    s=sum(6<<(3*i) for i in range(m))
    assert losses(g)[s]==m
    for i in range(m):
        g=check_identity(g,2<<(3*i),4<<(3*i))
        assert losses(g)[s]==m-i-1


if __name__=='__main__':
    print('Two-edge counts from identical pair summaries:',*collision())
    for m in (1,2,3):depth(m)
    print('Loss identity verified for every deletion mask on the test extensions.')
