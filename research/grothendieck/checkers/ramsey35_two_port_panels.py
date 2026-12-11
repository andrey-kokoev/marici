"""Compare immediate growth with a two-panel search and its controls."""
from collections import Counter
from itertools import combinations
from ramsey35_member_profile import catalogue


def check(n, edges):
    adj = [0]*n
    for i,j in edges:
        adj[i] |= 1<<j
        adj[j] |= 1<<i
    independent = [0]
    for i,nb in enumerate(adj):
        independent += [s | 1<<i for s in independent if not s&nb]
    fours = [s for s in independent if s.bit_count()==4]
    full = (1<<len(fours))-1
    misses = [sum(1<<j for j,t in enumerate(fours) if not (1<<i)&t) for i in range(n)]
    panels = [(0,full,0)] + [(1<<i,misses[i],adj[i]) for i in range(n)]
    for i,j in combinations(range(n),2):
        if not adj[i]&(1<<j): panels.append((1<<i|1<<j,misses[i]&misses[j],adj[i]|adj[j]))
    best=relaxed=5; witness=None
    for idx,(p,m,a) in enumerate(panels):
        for q,h,_ in panels[idx:]:
            if p&q or m&h: continue
            size=(p|q).bit_count();relaxed=min(relaxed,size)
            if not a&q and size<best: best,witness=size,p|q
    truth=min((s.bit_count() for s in independent if all(s&t for t in fours)),default=5)
    assert best==truth
    return best,relaxed,witness,fours

if __name__=='__main__':
    exact=Counter();false=Counter();ex={}
    for n in range(1,14):
        for idx,e in enumerate(catalogue(n),1):
            k,r,s,f=check(n,e);exact[k]+=1
            if k==5:false[r]+=1
            if k not in ex:ex[k]=(n,idx,s,len(f))
    print('minimum size (5=no row)',exact,'relaxed on terminal',false,'first cases',ex)
