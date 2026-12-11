"""Batch extension experiment: independent row proposals followed by pair and triple checks."""
from itertools import combinations
from collections import Counter


def repair(rows, original, d, mode):
    # Work in the increased class D: a row is its set of D contacts.
    V=set(range(len(rows))); n=len(V); oldD=[r if d else V-r-{i} for i,r in enumerate(rows)]
    contacts=[oldD[i]|{i} for i in original]; added=[set() for i in original]
    for a,b in combinations(range(len(original)),2):
        i,j=original[a],original[b]
        if j not in oldD[i]:continue
        common=V-contacts[a]-contacts[b]; k=3 if d else 2
        groups=[q for q in combinations(common,k) if all(y not in oldD[x] for x,y in combinations(q,2))]
        freq=Counter(x for q in groups for x in q)
        if not freq:continue
        hit={x for x in freq if freq[x]==max(freq.values())}
        assert all(hit.intersection(q) for q in groups)
        if mode in ('first','both'):added[a]|=hit
        if mode in ('last','both'):added[b]|=hit
    out=[set(r) for r in rows]
    for b,i in enumerate(original):
        ds=contacts[b]|added[b]; s=set(ds if d else V-ds)
        # A D edge of originals forces U for their copies. Use D on the other pairs.
        s.update(n+a for a,j in enumerate(original[:b]) if (j not in oldD[i])==d)
        out.append(s)
        for x in s:out[x].add(n+b)
    return out


def bad(g,n):
    for v in range(n,len(g)):
        for k,red in ((4,True),(5,False)):
            for t in combinations([i for i in range(v) if (i in g[v])==red],k-1):
                if all((j in g[i])==red for i,j in combinations(t,2)): return t+(v,)


def wire_three(g,n):
    """Derive the three links from final old contacts. Return an obstruction or ok."""
    V=set(range(n)); rows=[r & V for r in g[n:]]
    assert len(rows)==3
    def clique(s,k,red):
        return any(all((j in g[i])==red for i,j in combinations(t,2)) for t in combinations(s,k))
    links={}; free=[]
    for i,j in combinations(range(3),2):
        a,b=rows[i],rows[j]; force_blue=clique(a&b,2,True); force_red=clique(V-a-b,3,False)
        if force_red and force_blue:return 'pair clash'
        if force_red or force_blue: links[i,j]=force_red
        else:free.append((i,j))
    for p in free: links[p]=True not in links.values()
    for (i,j),red in links.items():
        for x,y in ((n+i,n+j),(n+j,n+i)):
            if red:g[x].add(y)
            else:g[x].discard(y)
    return 'triple clash' if bad(g,n) else 'ok'


def append_guard(prefix, n, d, proposed):
    """Keep all prefix links. Plan the next row before writing any of its entries.

    n is the old branch size, d the increased class (True = first class).
    Keep all links to post-branch vertices in the unchanged class. Every
    pending unchanged-class clique must then be hit at an OLD vertex.
    """
    v=len(prefix); red=set(proposed) & set(range(n))
    if not d: red.update(range(n,v))
    unchanged=[x for x in range(v) if (x in red)!=d]
    hits=set()
    for q in combinations(unchanged,4 if d else 3):
        if all((j in prefix[i])!=d for i,j in combinations(q,2)):
            old=[i for i in q if i<n]
            if not old: return None
            hits.add(min(old))
    if d: red.update(hits)
    else: red.difference_update(hits)
    out=[set(r) for r in prefix]+[red]
    for x in red:out[x].add(v)
    return out,hits


def branch(n):
    p,d = ([0,1,7,8,6,4,12,3],{1,5,8,12}) if n==13 else ([0,1,6,8,5,11,15,12],{1,2,4,8,9,13,15,16})
    p+=sorted(set(range(n))-set(p));return [{j for j,y in enumerate(p) if (x-y)%n in d} for x in p]

if __name__=='__main__':
    for n in (13,17):
        g=branch(n)
        for mode in ('first','last','both'):
            counts=Counter(); witness={}
            for t in combinations(range(n),3):
                h=repair(g,t,n==13,mode); q=bad(h,n); key=sum(x>=n for x in q) if q else 0
                counts[key]+=1;witness.setdefault(key,(t,q))
            print(n,mode,sorted(counts.items()),witness)
        counts=Counter(); hit_counts=Counter()
        for t in combinations(range(n),3):
            h=repair(g,t,n==13,'first'); result=wire_three(h,n); counts[result]+=1
            if result=='triple clash':
                v=n+2; prefix=[r-{v} for r in h[:v]]
                assert bad(prefix,n) is None
                fixed,hits=append_guard(prefix,n,n==13,h[v])
                assert bad(fixed,n) is None and all((r-{v})==s for r,s in zip(fixed,prefix))
                hit_counts[len(hits)]+=1
        print(n,'pair wiring',counts,'triple repairs by number of old contacts changed',hit_counts)
