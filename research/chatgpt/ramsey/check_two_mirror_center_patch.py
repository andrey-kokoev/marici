"""Local field-embedding audit of the ordered RS,SA patch; no reference chart or completion."""
from itertools import combinations,permutations
from functools import lru_cache
from check_cga_isolated_root import shape,P,canonical
from check_isolated_ordered_pullback import words,admissible,run,read,depth_one

sq={i*i%17 for i in range(1,17)}
def red(a,b):return (a-b)%17 in sq
def cycle(i,j):return abs(i-j) in (1,4)
pairs=list(combinations(range(5),2))
ws=[w for w in words() if admissible(w)]
w,=[w for w in ws if len(w)==2]
def copy(v):return tuple(run(z,v) for z in shape)
first,second,double=copy(w[:1]),copy(w[1:]),copy(w)

@lru_cache(None)
def rows(c,t):
    src=dict(zip(shape,c));holes=[i for i,z in enumerate(t) if z not in src];out=[]
    for vals in permutations(set(range(17))-set(c),len(holes)):
        m={z:src[z] for z in t if z in src};m.update(zip([t[i] for i in holes],vals))
        if all(red(m[t[i]],m[t[j]])==cycle(i,j) for i,j in pairs):out.append(m)
    return out

from reflected_field_evidence import Evidence,cli

def audit():
    evidence=Evidence()
    live=set(shape).union(*(copy(w) for w in ws if len(w)==1));totals={}
    patch=set(shape)|set(first)|set(second)
    length_pairs=[(u,v) for u,v in combinations(sorted(patch),2) if sum((a-b)**2 for a,b in zip(u,v))==4]
    print('new mark-length pairs:',[(tuple(map(int,u)),tuple(map(int,v))) for u,v in length_pairs if not read(u,v,ws)])
    for t in permutations(range(1,17),3):
        c=(16,1,*t)
        if len({frozenset(x*pow(4,k,17)%17 for k in range(4)) for x in c[1:]})!=4 or not all(red(c[i],c[j])==cycle(i,j) for i,j in pairs):continue
        for x in live-set(shape):
            pins=[(i,b) for i,z in enumerate(shape) for b in read(x,z,ws)]
            pins.extend((i,True) for i,z in enumerate(shape) if sum((a-b)**2 for a,b in zip(x,z))==4);pins.append((0,canonical(x)))
            if not all(red(0,c[i])==b for i,b in pins):continue
            home,=(copy(v) for v in ws if len(v)==1 and x in copy(v));
            homes=[h for h in rows(c,home) if h[x]==0]
            if not homes:continue
            for h in homes:evidence.add('home',x,dict(zip(shape,c))|h)
            got=[False,False,False];double_pairs=[(double[i],double[j],cycle(i,j)) for i,j in pairs if depth_one(double[i]) and depth_one(double[j])]
            for a in rows(c,first):
                for b in rows(c,second):
                    m=dict(zip(shape,c))|a|b
                    if len(set(m.values()))!=len(m) or any((v==0)!=(z==x) for z,v in m.items()):continue
                    for h in homes:
                        if any((z in m and m[z]!=v) or (z not in m and v in m.values()) for z,v in h.items()):continue
                        got[0]=True;full=m|h
                        failed=[(u,v,r) for u,v,r in double_pairs if red(m[u],m[v])!=r];evidence.add('ordered',x,full,failed)
                        if failed:continue
                        got[1]=True
                        failed=[(u,v,True) for u,v in length_pairs if not red(m[u],m[v])];evidence.add('metric',x,full,failed)
                        if not failed:got[2]=True
            totals.setdefault(x,[]).append((c,got))
    for x,states in sorted(totals.items()):print(tuple(map(int,x)),len(states),sum(flags[0] for _,flags in states),sum(flags[1] for _,flags in states),sum(flags[2] for _,flags in states))

    return evidence

if __name__=='__main__':cli(audit)
