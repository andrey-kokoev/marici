"""Cross-parent reuse by exact relabeling of live one-root stay interfaces.
Compute the local weight histogram once per type, then multiply by occurrences.
Also test linear expansion before quotienting when only the first moment is needed.
"""
from collections import Counter
from itertools import permutations,product,combinations_with_replacement
from functools import lru_cache
from ramsey_stay_sandwich_mobius import MissMessages
from ramsey_stay_sandwich import minimal,PARENTS,spectrum


def canonical(g,D,outer,msg):
    V=[i for i in range(len(g)) if D>>i&1];images=[]
    for p in permutations(V):
        def move(x):return sum(1<<i for i,v in enumerate(p) if x>>v&1)
        images.append((tuple(move(g[v]) for v in p),tuple(sorted(map(move,outer))),tuple(sorted((tuple(sorted(map(move,c))),w) for c,w in msg))))
    return min(images)


def types(g):
    m=MissMessages(g);whole=Counter();linear=Counter();impossible=0
    for x,y in product(m.T,m.Y):
        D=m.full&~(x|y);outer=minimal(a&D for a in m.M)
        if 0 in outer:impossible+=1;continue
        msg=Counter()
        for c,w in m.message(y,D).items():
            c=minimal(outer+c)
            if 0 not in c:
                msg[tuple(t for t in c if t not in outer)]+=w
                linear[canonical(g,D,c,())]+=w
        whole[canonical(g,D,outer,tuple(msg.items()))]+=1
    return whole,linear,impossible

@lru_cache(None)
def hist(key):
    g,outer,msg=key;I=[s for s in range(1<<len(g)) if not any(s>>i&1 and s&v for i,v in enumerate(g))];result=Counter()
    for a,b,c in combinations_with_replacement(I,3):
        def hit(x):return sum(bool(x&t) for t in (a,b,c))>=2
        if all(map(hit,outer)):
            mult=1 if a==c else 3 if a==b or b==c else 6
            result[sum(w for cc,w in msg if all(map(hit,cc)))]+=mult
    return result

def mass(k):return sum(j*v for j,v in hist(k).items())

def main():
    A,B=[types(g) for g in PARENTS]
    for i,(label,calc) in enumerate([('whole',mass),('linear',lambda k:sum(hist(k).values()))]):
        a,b=A[i],B[i];keys=set(a)|set(b);common=set(a)&set(b);active={k for k in keys if calc(k)}
        print(label,'A,B,union,shared',len(a),len(b),len(keys),len(common),'positive/shared positive',len(active),len(active&common))
        for src in (a,b):
            print('occurrences total/shared',sum(src.values()),sum(src[k] for k in common),'mass shared/exclusive',sum(src[k]*calc(k) for k in common),sum(src[k]*calc(k) for k in keys-common))
        print('largest shared frequency difference',(lambda k:(k,a[k],b[k],calc(k)))(max(common,key=lambda k:abs((a[k]-b[k])*calc(k)))))
        for k in common:
            if a[k]!=b[k] and calc(k)>0 and len(k[0])<=3:print('small shared example',k,a[k],b[k],calc(k));break
    for index,(h,L,imp) in enumerate((A,B)):
        pred=Counter()
        for k,n in h.items():pred.update({j:v*n for j,v in hist(k).items()})
        assert pred==spectrum(PARENTS[index]) and sum(j*v for j,v in pred.items())==sum(n*sum(hist(k).values()) for k,n in L.items());print('verified',sorted(pred.items()),'outer impossible',imp)

if __name__=='__main__':main()
