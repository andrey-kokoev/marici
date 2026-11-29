"""Exhaust safe single equality classes up to site renaming. A 3-star or triangle
already fails, so only paths, isolated sites, and cycles of length >=4 occur."""
from collections import Counter
from ramsey_merge_greedy import tables,ix

def shapes(n,lo=(1,False)):
 if not n:yield ();return
 for size in range(lo[0],n+1):
    for cycle in ([False,True] if size>=4 else [False]):
        part=size,cycle
        if part<lo:continue
        for rest in shapes(n-size,part):yield (part,)+rest

def edges(shape):
 g=[];v=0
 for size,cycle in shape:
    g.extend(ix[i,i+1] for i in range(v,v+size-1))
    if cycle:g.append(ix[v,v+size-1])
    v+=size
 return g

def safe(cases,g):
 for a,b in cases:
    one=zero=a
    for i in g:one&=b[i];zero&=a^b[i]
    if not(one|zero):return False
 return True
if __name__=='__main__':
 cases=list(tables(3))+list(tables(4));good=[];counts=Counter()
 for s in shapes(9):
    g=edges(s);ok=safe(cases,g);counts[len(g),ok]+=1
    if ok:good.append((len(g),s))
 print('tested',sum(counts.values()),'shapes',sorted(counts.items()));m=max(n for n,s in good);print('largest',m,[s for n,s in good if n==m])
