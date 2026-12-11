"""Prove the two remaining implications by splits and four-site deductions."""
from functools import lru_cache
from itertools import combinations
from check_no_left_pivot_changes import problem,edge,index,NS,ES,u,v


def derive(extra,assume,known=()):
    t,_=problem(extra);clauses=[]
    for q in combinations(range(14),4):
        es=list(combinations(q,2))
        for c,s in ((1,1),(2,-1)):
            if not any(t[e]==c for e in es):clauses.append((q,tuple(s*index(e) for e in es if not t[e])))
    def propagate(seed):
        facts=set(seed);trace=[]
        while True:
            change=False
            for q,c in clauses:
                if any(x in facts for x in c):continue
                left=[x for x in c if -x not in facts]
                if not left or len(left)==1:
                    x=left[0] if left else 0;trace.append((x,q,tuple(-y for y in c if y!=x)))
                    if not x:
                        need={0};out=[]
                        for y,r,ds in reversed(trace):
                            if y in need:need.update(ds);out.append((y,r))
                        return None,list(reversed(out))
                    facts.add(x);change=True
            if not change:return frozenset(facts),None
    lits=sorted({abs(x) for _,c in clauses for x in c})
    @lru_cache(None)
    def search(seed,depth):
        facts,p=propagate(seed)
        if p is not None:return ('leaf',p)
        if not depth:return None
        for z in lits:
            if z in facts or -z in facts:continue
            a=search(facts|{z},depth-1)
            if a is None:continue
            b=search(facts|{-z},depth-1)
            if b is not None:return (z,a,b)
    for depth in range(5):
        root=search(frozenset([*assume,*known]),depth)
        if root:break
    assert root
    def show(x):return ('+' if x>0 else '-')+'/'.join(NS[i] for i in ES[abs(x)-1]) if x else 'conflict'
    # Replay each leaf from branch assumptions alone, so no hidden inherited facts.
    def emit(node,seed,indent):
        if node[0]=='leaf':
            _,p=propagate(seed);assert p is not None
            for y,q in p:print(indent,','.join(NS[i] for i in q),'->',show(y))
            return
        z,a,b=node
        for x,n in ((z,a),(-z,b)):
            print(indent,'Assume',show(x));emit(n,seed|{x},indent+' ')
    print('Wrong sign assumptions:',[show(x) for x in assume],'; split depth',depth)
    print('Previously proved signs:',[show(x) for x in known]);emit(root,set(assume)|set(known),'')

if __name__=='__main__':
    known=[]
    for sign,a,b in [(1,'R','tR'),(-1,'gS','tR'),(-1,'Q','tQ'),(1,'gN','tQ'),(-1,'gS','tP')]:
        z=sign*index(edge(a,b));derive([],[-z],known);known.append(z)
    n=index(edge('N','gS'));derive([v],[-n],known);known.append(n)
    derive([u,v],[-index(edge('S','gN')),index(edge('N','dP'))],known)
