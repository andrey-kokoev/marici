"""Canonical host comparison with the 22 labels fixed pointwise. The
outside contact words are distinct, hence determine the only possible map."""
from itertools import combinations

def normalize(lines,G):
    orders=[];edges=[];words=[]
    for line in lines:
        ix,*mp=map(int,line.split());g=G[ix];out=sorted((sum((g[v]>>w&1)<<i for i,w in enumerate(mp)),v) for v in set(range(42))-set(mp));assert len(set(a for a,v in out))==20;order=mp+[v for a,v in out];orders.append(order);words.append([a for a,v in out]);edges.append({(i,j) for i,j in combinations(range(42),2) if g[order[i]]>>order[j]&1})
    assert all(w==words[0] for w in words);assert edges[0]==edges[1] and edges[2]==edges[3];delta,=edges[0]^edges[2];assert min(delta)>=22
    return orders,delta
