"""Transport the four-link obligation, including blank writes, under D4.
Vertices in boundary order: u,x,v,y. The diagonals uv and xy are first-class.
R(i)=i+1; F(i)=1-i swaps the two diagonal roles. Symbols count operations.
"""
from itertools import product

R=(1,2,3,0); F=(1,0,3,2); I=tuple(range(4))
EDGE=tuple(frozenset((i,(i+1)%4)) for i in I)

def compose(g,h): return tuple(g[h[i]] for i in I)

def edge_map(g):return tuple(EDGE.index(frozenset(g[i] for i in e)) for e in EDGE)

def move(s,p):
    t=list(s)
    for i,j in enumerate(p):t[j]=s[i]
    return tuple(t)

def obligation(s):
    if 0 in s:return ('met',None)
    blanks=[i for i in I if s[i]==-1]
    if not blanks:return ('conflict',None)
    if len(blanks)==1:return ('write second',blanks[0])
    return ('open',None)

def test_symmetry():
    current={I:1}; all_words=1; actions={I}
    for _ in range(12):
        nxt={}
        for h,count in current.items():
            for g in (R,F):
                gh=compose(g,h);nxt[gh]=nxt.get(gh,0)+count
                assert edge_map(gh)==compose(edge_map(g),edge_map(h))
        current=nxt;actions.update(nxt);all_words+=sum(nxt.values())
    assert len(actions)==8 and all_words==8191
    checks=0
    for s in product((-1,0,1),repeat=4):
        status,forced=obligation(s)
        for g in actions:
            p=edge_map(g)
            assert obligation(move(s,p))==(status,None if forced is None else p[forced])
            checks+=1
    assert checks==648
    return all_words,len(actions),checks

if __name__=='__main__':print('words, actions, state/action checks:',test_symmetry())
