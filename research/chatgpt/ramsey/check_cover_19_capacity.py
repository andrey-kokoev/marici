"""Pair certificate for a miss on 19. No pins on the cover and no third site."""
from itertools import combinations, combinations_with_replacement
from check_cover_mixed_cliques import frame, transport


def miss_rows(g):
    clauses = [tuple((i + 1) * (1 - 2*y) for i in q)
               for k,y in ((3,1),(4,0)) for q in combinations(sorted(g),k)
               if all((j in g[i]) == y for i,j in combinations(q,2))]
    def visit(facts):
        while True:
            count = len(facts)
            for cl in clauses:
                if any(v in facts for v in cl):continue
                free = [v for v in cl if -v not in facts]
                if not free:return
                if len(free)==1:facts.add(free[0])
            if len(facts)==count:break
        for i in sorted(g):
            v=i+1
            if v not in facts and -v not in facts:
                for lit in (v,-v):yield from visit(facts | {lit})
                return
        yield {i for i in g if -(i+1) in facts}
    yield from visit({-20})


def check(g):
    rows=list(miss_rows(g));assert len(rows)==46 and 17 in g[14]
    choices={2:[(1,13,19)],1:[(0,5,15),(0,8,15),(0,2,19)],0:[(12,15,16)]}
    for qs in choices.values():
        for q in qs:assert all(j not in g[i] for i,j in combinations(q,2))
    for a,b in combinations_with_replacement(rows,2):
        assert not ({14,17} & (a|b))
        assert any(set(q)<=a&b for q in choices[int(13 in a)+int(13 in b)])

if __name__=='__main__':
    ref=frame((0,1))
    for i in range(5):
        for j in ((i+1)%5,(i-1)%5):
            g=frame((i,j));d=transport(ref,g,(i,j));check({v:{w for w in d if d[w] in g[d[v]]} for v in d})
    print('All ten marks: every pair missing 19 has a shared Y edge and a shared missed N triple.')
