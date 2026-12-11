"""Maximal gain supports. Pair-union facets transport the next named arrows.
Bit masks use 0-based old labels, followed by the new root. No child maxima in fast().
"""
from itertools import combinations
from collections import defaultdict


def independent(g):
    L=[0]
    for i,row in enumerate(g):L += [t|1<<i for t in L if not t&row]
    return L

def facets(xs):
    top=[]
    for x in sorted(set(xs),key=lambda x:(-x.bit_count(),x)):
        if not any(x&f==x for f in top):top.append(x)
    return tuple(sorted(top))

def family(I,domain,k):
    witnesses=[t for t in I if t.bit_count()==k]
    return facets(x for x in domain if any(not x&t for t in witnesses))

def extend(g,s):return tuple(row|((s>>i&1)<<len(g)) for i,row in enumerate(g))+(s,)

def fast(I,n,s,old,union):
    # old = legal-row facets at the new threshold, union = pair-union facets one lower.
    covers=[f for f in union if f&s==s]
    return facets(list(old)+[(f&~s)|(1<<n) for f in old]+[t for f in covers for t in I if t&f==t])

def search():
    # Different degree sequences rule out parent isomorphism. The chosen queries are legal in both.
    for n in range(2,7):
        edges=list(combinations(range(n),2));groups=defaultdict(list)
        for code in range(1<<len(edges)):
            g=[0]*n
            for j,(i,k) in enumerate(edges):
                if code>>j&1:g[i]|=1<<k;g[k]|=1<<i
            if any(g[i]&g[j] for i,j in edges if g[i]>>j&1):continue
            I=independent(g);a=max(map(int.bit_count,I));F=family(I,I,a);near=family(I,I,a-1)
            # Only negative new pair can need union info. Compare same S,T legal on both.
            for h,J in groups[a,F]:
                if sorted(x.bit_count() for x in h)==sorted(x.bit_count() for x in g):continue
                both=set(J)&set(I)
                for s in sorted(both):
                    c=a+int(any(s&f==s for f in F))
                    for t in sorted(both):
                        def gain(K):return (any(x.bit_count()==c and not x&t for x in K) or any(x.bit_count()==c-1 and not x&(t|s) for x in K))
                        if gain(I)!=gain(J):
                            print('equal top one-row facets',n,'graphs',h,g,'a',a,'F',F,'near',near,'rows',s,t,'child grade',c,'gains',gain(J),gain(I));return
            groups[a,F].append((g,I))


def test():
    path=tuple(sum(1<<j for j in range(8) if abs(i-j)==1) for i in range(8))
    for u in [33,36]:
        # First child H with 0,2 at root 8. Next root 9 has support {1}; 10 attaches to U.
        g=extend(extend(path,5),2);I=independent(g);a=max(map(int.bit_count,I));F=family(I,I,a);c=a+int(any(u&f==u for f in F));old=family(I,I,c);pair=family(I,{s|t for s in I for t in I},c-1)
        row=fast(I,len(g),u,old,pair);K=independent(extend(g,u));check=family(K,K,c);assert row==check
        print('U',u,'parent one-row, pair-union, child one-row facet counts',len(old),len(pair),len(row),'third named rows checked',len(K),'probe gain',any(400&f==400 for f in row))

def reconstruction_check():
    checked=0
    for n in range(1,6):
        E=list(combinations(range(n),2))
        for code in range(1<<len(E)):
            g=[0]*n
            for k,(i,j) in enumerate(E):
                if code>>k&1:g[i]|=1<<j;g[j]|=1<<i
            I=independent(g);a=max(map(int.bit_count,I));F=family(I,I,a);L=family(I,I,a-1)
            core=sum(1<<v for v in range(n) if not any(f>>v&1 for f in F))
            for i,j in E:
                u=(1<<i)|(1<<j);assert (not (g[i]>>j&1))==(u&core==u or any(u&f==u for f in L))
            checked+=1
    print('two-grade graph reconstructions',checked)

if __name__=='__main__':test();search();reconstruction_check()
