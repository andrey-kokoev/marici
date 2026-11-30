"""Five-label twofold and eight-label 2520-fold codes; compare rooted shapes."""
from collections import Counter
from itertools import combinations, permutations, product

from ramsey_2812_fourfold_code import attaches, edge, matchings, path, path_edges


def five():
    root, old = 5, (1,2,3,4)
    for M in matchings(old):
        for i,b in product(range(2),repeat=2):
            yield (0,M,i), frozenset(path_edges(path(M,2*i+b)))
        yield (0,M,2), frozenset(M)
        yield (0,M,2), frozenset(edge(x,y) for x,y in product(*M))
    for pair in combinations(old,2):
        p,q = (v for v in old if v not in pair)
        for shape in (0,1):
            masks = (0,1,2,4,5,6) if not shape else (0,1,2,3,4)
            for mask in masks:
                for u,z in (pair,pair[::-1]):
                    inside = {edge(p,z),edge(q,z)} if shape else {edge(p,q)}
                    yield (1,pair,shape,mask), frozenset(inside|{edge(root,u)}|attaches(u,mask,(p,q,z)))
        def fill(positive,x,y):
            return frozenset(({edge(p,q)} if positive else set())|
                             {edge(root,v) for v in pair}|
                             attaches(pair[0],x,(p,q))|attaches(pair[1],y,(p,q)))
        for shape in (0,1):
            for x,y in combinations(range(3 if shape else 4),2):
                if shape and (x,y)==(1,2):
                    continue  # These choices would complete a five-cycle.
                yield (2,pair,shape,x,y),fill(shape,x,y)
                yield (2,pair,shape,x,y),fill(shape,y,x)
        for x in (1,2,3):
            yield (2,pair,'equal',x),fill(0,x,x)
            yield (2,pair,'equal',x),fill(1,x%3,x%3)
    for i,M in enumerate(((1,2),(3,4))):
        for mask in range(1,8):
            for b in M:
                A = tuple(v for v in old if v!=b)
                yield (3,i,mask),frozenset({edge(root,v) for v in A}|attaches(b,mask,A))


def on_edge(A,pair):
    for rows in product((0,1,2),repeat=3):
        if 1 in rows and 2 in rows:
            single = {a for a,s in zip(A,rows) if s and rows.count(s)==1}
            yield single,{edge(a,pair[s-1]) for a,s in zip(A,rows) if s}


def eight():
    old,root = tuple(range(1,8)),8
    for A in combinations(old,2):
        B = tuple(v for v in old if v not in A)
        base = {edge(root,v) for v in A}
        for tail in permutations(B[1:]):
            if tail[0]>tail[-1]:
                continue
            p = (B[0],*tail)
            inside = path_edges(p)|{edge(p[0],p[-1])}
            for i in range(5):
                a,b,c,d = (p[(i+j)%5] for j in range(1,5))
                for local in ((a,c),(b,d)),((b,d),(a,c)):
                    yield 'cycle: two pairs',frozenset(base|inside|{edge(x,y) for x,r in zip(A,local) for y in r})
                a,b,c = (p[(i+j)%5] for j in range(2,5))
                for local in ((a,c),(b,)),((b,),(a,c)):
                    yield 'cycle: pair and singleton',frozenset(base|inside|{edge(x,y) for x,r in zip(A,local) for y in r})
    for A in combinations(old,3):
        B = tuple(v for v in old if v not in A)
        base = {edge(root,v) for v in A}
        for M in matchings(B):
            for (S,E),(T,F) in product(on_edge(A,M[0]),on_edge(A,M[1])):
                if not S&T:
                    tag = 'matching: one double' if len(S)+len(T)==3 else 'matching: two doubles'
                    yield tag,frozenset(base|set(M)|E|F)
            for bits in range(4):
                a,b,c,d = path(M,bits)
                inside = path_edges((a,b,c,d))
                for k,rows in enumerate((((a,d),(b,),(a,c)),((a,d),(b,d),(c,)),((a,d),(b,d),(a,c)))):
                    for choice in permutations(A):
                        yield ('path',k),frozenset(base|inside|{edge(x,y) for x,r in zip(choice,rows) for y in r})


def census():
    L = [frozenset()]
    for n in range(1,9):
        choices = [(set(s),set(combinations(s,2))) for k in range(4) for s in combinations(range(1,n),k)]
        triples = [(s,p) for s,p in choices if len(s)==3]
        L = [E|{(i,n) for i in S} for E in L for S,P in choices
             if not P&E and all(T&S or q&E for T,q in triples)]
        if n>=5:
            t = [set(combinations(s,2)) for s in combinations(range(1,n+1),3)]
            yield n,{E for E in L if any(not E&P for P in t)}


def rooted_weights(n,fillings):
    import igraph as ig
    types = Counter()
    for E in fillings:
        g = ig.Graph(n,[(a-1,b-1) for a,b in E])
        q = g.canonical_permutation(color=[0]*(n-1)+[1])
        types[tuple(sorted(g.permute_vertices(q).get_edgelist()))] += 1
    return dict(sorted(Counter(types.values()).items()))


if __name__=='__main__':
    sets = dict(census())
    for n,code,weight,count in ((5,five,2,155),(8,eight,2520,7)):
        rows = list(code())
        assert len(rows)==len({G for _,G in rows})==len(sets[n])
        assert {G for _,G in rows}==sets[n]
        choices = Counter(r for r,_ in rows)
        assert len(choices)==count and set(choices.values())=={weight}
        print(n,'code:',count,'records of',weight)
    for n,fillings in sets.items():
        hist = rooted_weights(n,fillings)
        assert sum(w*c for w,c in hist.items())==len(fillings)
        print(n,'rooted shape count:',sum(hist.values()),'; weight -> number of shapes:',hist)
