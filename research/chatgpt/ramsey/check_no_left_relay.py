"""Factor contact implications through signs on intermediate pairs."""
from itertools import combinations, product
from check_no_left_force_sites import QQ,observations,refute

NS='P Q R S N gP gS gN dP dQ dN tP tQ tR'.split();ES=list(combinations(range(14),2))
def system():
    a,b=[observations(k,(0,1,2))[1] for k in (QQ(4,3),QQ(7,4))];t={e:a[e] if a[e]==b[e] else 0 for e in a};ids={e:i for i,e in enumerate(ES,1)};groups=[]
    for q in combinations(range(14),4):
        es=[e for e in combinations(q,2) if e!=(4,7)]
        for c in (1,2):
            if not any(t[e]==c for e in es):groups.append((set(q),tuple((1 if c==1 else -1)*ids[e] for e in es if not t[e])))
    return groups,[ids[e] for e in [(5,8),(8,12),(1,9)]]

def run():
    groups,(a,b,t)=system();cs=[c for _,c in groups]
    def edge(x,y):return 1+ES.index(tuple(sorted((NS.index(x),NS.index(y)))))
    u,v=edge('Q','tR'),edge('dQ','tQ')
    def possible(*args):return not refute(cs+[(x,) for x in args])
    for i,j in product((1,-1),repeat=2):
        both=i==j==1
        assert possible(i*u,j*v,t)==(not both)
        assert possible(i*u,j*v,-t)==both
        assert possible(i*u,j*v,a)==both
        assert possible(i*u,j*v,b)==(not both)
    # A single intermediate sign cannot explain either implication.
    for z in {abs(x) for c in cs for x in c}-{a,b,t}:
        for s in (z,-z):
            for contact,wrong in ((a,t),(b,-t)):
                assert possible(contact,s) or possible(wrong,-s)
    print('Q/dQ negative iff Q/tR and dQ/tQ are both positive. No one-pair relay.')

if __name__=='__main__':run()
