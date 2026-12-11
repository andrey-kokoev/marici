"""Diagnostic: close signed contact implications on old-clique obligations.
No row masks, enumeration of triples, or prospective fourth row.
"""
from check_slot_roles import state,local_roles,clauses,close


def derive(g,extra=()):
    # Each sign is a separate literal; consecutive pairs are opposites.
    def lit(s,i,c):return 2*(len(g)*'ABC'.index(s)+i)+int(c)
    cs=[tuple(lit(*p) for p in q) for q in clauses(g)]
    units=[lit(s,i,True) for s in 'ABC' for i in (17,18,19)]
    units += [lit(s,i,s==role) for s in 'ABC' for i,role in [(15,'A'),(14,'B')]]
    units.extend(lit(*p) for p in extra)
    n=6*len(g);pre=signed_closure(n,cs,units);top=1<<n
    if pre is None:return None
    return {s:({i for i in range(len(g)) if pre[lit(s,i,True)]&top},
               {i for i in range(len(g)) if pre[lit(s,i,False)]&top}) for s in 'ABC'}


def signed_closure(n,cs,units):
    top=1<<n;allbits=2*top-1
    # pre[l] stores established sufficient conditions for l. Bit n is unconditional.
    pre=[1<<i for i in range(n)]
    for l in units:pre[l]|=top
    while True:
        before=pre.copy()
        for l in range(n):
            # A condition implying both signs is impossible.
            clash=pre[l]&pre[l^1]
            if clash&top:return None
            while clash:
                b=clash&-clash;clash-=b;pre[(b.bit_length()-1)^1]|=top
        for l in range(n):
            if pre[l]&top:pre[l]=allbits
        for q in cs:
            # If all the other members of an obligation fail under a condition,
            # that same condition implies the remaining member.
            for j,l in enumerate(q):
                both=allbits
                for k,w in enumerate(q):
                    if k!=j:both&=pre[w^1]
                pre[l]|=both
        for l,p in enumerate(pre):
            b=p&(top-1)
            while b:
                x=b&-b;b-=x;i=x.bit_length()-1
                pre[l]|=pre[i];pre[i^1]|=1<<(l^1)
        if pre==before:return pre

if __name__=='__main__':
    g=state();local_roles(g)
    # A and C miss both 3 and 14. The blue triple {1,3,14} must
    # receive a red contact from A or C. Exclude C at 1 by contradiction.
    assert all(j not in g[i] for i,j in [(1,3),(1,14),(3,14)])
    assert derive(g,[('C',1,True)]) is None
    result=derive(g,[('A',1,True)])
    for s,(red,blue) in result.items():
        assert not red&blue
        print(s,'meets',sorted(red),'open',sorted(set(range(len(g)))-red-blue))
    assert result['C'][0]=={0,2,5,6,9,10,13,17,18,19}
    assert len(result['C'][0]|result['C'][1])==len(g)
    # Conditional lemma, not a selection rule: the second-class A--6 link
    # now determines all remaining entries by ordinary unit implications.
    fixed={(s,i):b for s,(R,B) in result.items() for b,W in [(True,R),(False,B)] for i in W}
    fixed['A',6]=False
    values,_,_=close(list(clauses(g)),fixed);assert len(values)==3*len(g)
    for s in 'ABC':print('if A misses 6:',s,sorted(i for (t,i),b in values.items() if t==s and b))
