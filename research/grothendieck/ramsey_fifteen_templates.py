"""Classify shared b=15 lower hit signatures via the bounded Venn diagram.
See ramsey_fifteen_templates.md. This test does not use any cover coefficients.
"""
from collections import defaultdict
from itertools import combinations
from math import factorial, prod


def bounded():
    # AC is the smaller of AC,AD (unique since hit counts >=2 are distinct).
    for N in range(12):
        for a in range(2,N):
            for c in range(2,N):
                common=a+c-N
                if common<0:continue
                for i in range(N-c+1):  # D in A only
                    for j in range(N-a+1):  # D in C only
                        for l in range(common+1):yield N,a,c,i,j,l


def blocks(v,x):
    N,a,c,i,j,l=v;d=x+i+j+l
    # Each list is unordered; the last four singleton terms on X are
    # 2, AC=N, AD=x+a+j, and ACD=x+N.
    if x+a+j<=N:return (),()
    return (2,a,a+1,c,c+1,N),(d,d+1,x+c+i,x+c+i+1,x+a+j,x+N)


def starts(rr):
    rr=sorted(rr)
    if len(set(rr))!=len(rr) or rr[0]<2 or any(y!=x+1 for x,y in zip(rr[::2],rr[1::2])):return ()
    return tuple(rr[::2])


def shared(v,x):
    lo,hi=blocks(v,x)
    if not lo:return None
    ss=starts(lo+hi)
    # Each side on Y has two nontrivial pin sets with sizes s,t and union u.
    # Its private singleton is counted separately. Pins cannot cross sides.
    costs=[]
    for t in combinations(ss,3):
        u=tuple(sorted(set(ss)-set(t)))
        if t[0]+t[1]>=t[2] and u[0]+u[1]>=u[2]:costs.append(2+t[2]+u[2])
    if not costs:return None
    hit=(0,1,1,*sorted(lo+hi));return hit,min(costs)


TAIL={(1,2,4,5,6,7):[(7,3,5,0,1,0)],
      (2,3,4,5,6,7):[(7,3,5,0,1,1),(7,5,3,1,1,0)],
      (1,2,3,4,6,7):[(7,5,3,0,1,0)]}


def classify():
    # With x>=25, low <=12, high >=25, and even two lows cannot reach
    # one high. Conversely two highs can reach any high (offset <=12).
    tail=defaultdict(list);by_hit=defaultdict(list)
    for v in bounded():
        for x in range(25):
            ans=shared(v,x)
            if ans:by_hit[ans[0]].append((v,x,ans[1]))
        ans=shared(v,25)
        if ans:
            lo,hi=blocks(v,25);assert sorted(lo)==list(range(2,8))
            tail[tuple(sorted(y-25 for y in hi))].append(v)
    assert dict(tail)==TAIL
    return by_hit


# On X use bit order u,A,v,C,D. At x=9 add one type-16 pin per
# subsequent gap step. These are certificates, not exhaustive upper counts.
UPPER={
 (1,2,4,5,6,7):{2:2,4:3,8:3,16:5,5:1,10:1,17:2,18:1,24:2,26:1},
 (2,3,4,5,6,7):{2:3,4:2,8:1,16:4,5:1,10:1,17:3,18:2,24:2,26:1},
 (1,2,3,4,6,7):{2:4,4:2,8:1,16:4,5:1,10:1,17:3,18:1,24:2,26:1},
}
EXTRA={1:2,2:1,4:1,8:4,16:3,5:1,6:1,10:1,17:1,24:2,25:1,26:1}


def lower(p,terms):
    total=0
    for (N,a,c,i,j,l),x,_ in terms:
        atoms=[N-c-i,i,N-a-j,j,a+c-N-l,l,x]
        # Two assignments of the singleton edge endpoint and two choices
        # for the leaf C. The strict AC<AD normalization prevents duplicates.
        H=N+x
        total+=4*factorial(p)//(factorial(p-H-2)*prod(factorial(n) for n in atoms))
    return total


def upper(h,cs,p):
    from ramsey_cover_union_mobius import independent_masks
    sets=independent_masks((2,1,24,4,4));used=sum(cs.values())
    assert set(cs)<=set(sets) and min(cs.values())>=0 and h[-1]+3<=used<=p+1
    powers={s:1<<(p+1-sum(v for t,v in cs.items() if t&s)) for s in sets}
    assert sum(powers.values())==sum(1<<(p-r) for r in h)
    w=factorial(p+1)//(factorial(p+1-used)*prod(factorial(n) for n in cs.values()))
    return w,sum(v for s,v in powers.items() if not s&16)


def verify():
    from ramsey_cover_union_mobius import shapes,independent_masks
    # At seven vertices the Mantel lower bound is 17 independent sets.
    known=[sorted(row.bit_count() for row in g) for n in range(7) for g in shapes(n)
           if len(independent_masks(g))==15]
    assert known==[[1,1,1,1,2],[3]*6]
    rows=classify();byH=defaultdict(list)
    for h,terms in rows.items():
        H=h[-1];byH[H].append(h);p=H+7
        assert min(m for _,_,m in terms)==p
        gap=H-7;suffix=tuple(t-gap for t in h[-6:]);special=suffix not in TAIL
        if special:
            assert H==15 and h==(0,1,1,*range(2,12),14,15);cs=EXTRA
        else:
            assert h[:9]==(0,1,1,*range(2,8));cs=UPPER[suffix].copy();cs[16]+=gap-9
        if H==13:cs={26:1,25:1,24:2,17:1,10:1,9:1,6:1,5:1,16:3,8:3,4:1,2:1,1:1}
        w,avoid=upper(h,cs,p);scaled=15*(p+1)*lower(p,terms)
        assert 7*scaled<=4*w,(H,suffix,w,scaled)
        if H>=16:
            assert sorted((v,x) for v,x,_ in terms)==sorted((v,gap) for v in TAIL[suffix])
            assert cs[16]<=gap
            assert avoid==sum(1<<(p-r) for r in h[:9])
    assert {H:len(hs) for H,hs in byH.items()}=={H:({13:1,14:3,15:4}.get(H,3)) for H in range(13,32)}
    # Beyond the bounded prefix, the structural tail argument in the note
    # reproduces precisely these same three families with H=7+x, x>=25.
    print('H=13: 1 signature; H=14: 3; H=15: 4; H>=16: 3 per H.')
    print('All prefix witnesses passed. All three tail witnesses pass the gap- and padding-step inequalities.')


if __name__=='__main__':verify()
