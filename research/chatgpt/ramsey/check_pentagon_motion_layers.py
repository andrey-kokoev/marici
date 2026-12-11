"""Forward layer trials on two specified branches. Seed motions act on contacts,
not on existing rows. Completion-host coordinates are used only to supply the
branch inputs for this diagnostic. A failed trial reports its first bad clique.
"""
from itertools import combinations

CYCLE=(0,1,4,2,3)

def motion_map(rows,step,offset,lift):
    n=len(rows); perm=list(range(n)); outside=list(range(5,n))
    for i,w in enumerate(CYCLE): perm[w]=CYCLE[(step*i+offset)%5]
    if lift=='seed': return perm
    def mask(x, transform):
        return sum(1 << ((step*i+offset)%5 if transform else i)
                   for i,w in enumerate(CYCLE) if w in rows[x])
    native=sorted(outside,key=lambda x:(mask(x,False),x))
    moved=sorted(outside,key=lambda x:(mask(x,True),x))
    if lift=='rank':
        for x,y in zip(moved,native): perm[x]=y
    elif lift=='exact':
        # Lift complete cycles of signature classes of equal multiplicity.
        buckets={m:[x for x in native if mask(x,False)==m] for m in range(32)}
        for m,b in buckets.items():
            if not b: continue
            cur=m
            while len(buckets[cur])==len(b):
                cur=mask(buckets[cur][0],True)
                if cur==m:
                    for x,y in zip(b,buckets[mask(b[0],True)]): perm[x]=y
                    break
    else: raise ValueError(lift)
    assert sorted(perm)==list(range(n))
    return perm


def layer(rows, motions, diagonal, lift='seed'):
    n=len(rows)
    out=[set(r) for r in rows]
    step,offset=1,0
    for j,v in enumerate(CYCLE):
        s,k=motions[j%len(motions)]
        step,offset=s*step,(s*offset+k)%5
        perm=motion_map(rows,step,offset,lift)
        contacts={x for x in range(n) if (diagonal if perm[x]==v else perm[x] in rows[v])}
        contacts.update(n+i for i,w in enumerate(CYCLE[:j]) if w in rows[v])
        out.append(contacts)
        for x in contacts:out[x].add(n+j)
    return out

def first_failure(g,start):
    for v in range(start,len(g)):
        for size,color in ((4,True),(5,False)):
            eligible=[w for w in range(v) if (w in g[v])==color]
            for t in combinations(eligible,size-1):
                if all((j in g[i])==color for i,j in combinations(t,2)):
                    return (*t,v)

def run(n,p,D,diag):
    p=p+sorted(set(range(n))-set(p))
    g=[{j for j,y in enumerate(p) if (x-y)%n in D} for x in p]
    F,R,I=(-1,0),(1,1),(1,0)
    for name,m in [('identity',[I]),('fixed reflection',[F,I,I,I,I]),('fixed rotation',[R,I,I,I,I]),('successive rotations',[R]),('F R F cycle',[F,R,F]),('R F R cycle',[R,F,R])]:
        for lift in ('seed','exact','rank'):
            h=layer(g,m,diag,lift); bad=first_failure(h,n)
            print(n,name,lift,'legal prefix order',bad[-1] if bad else len(h),'first bad group',bad)

if __name__=='__main__':
    run(13,[0,1,7,8,6,4,12,3],{1,5,8,12},True)
    run(17,[0,1,6,8,5,11,15,12],{1,2,4,8,9,13,15,16},False)
