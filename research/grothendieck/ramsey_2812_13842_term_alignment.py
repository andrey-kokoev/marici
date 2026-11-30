"""Align all terms of the two codes by deleting label 7 with root 6 fixed.

The seven-label factors usually use root 7. Swapping the names 6 and 7
transports those term definitions to the common root used here.
"""
from itertools import combinations

from ramsey_2812_fourfold_code import ROOT, REST, decode, edge, records


def source_term(record):
    d = record[0]
    if d == 0:
        return 0
    if d == 1:
        return 1 if record[3] == 'path' else 2
    if d == 2:
        return 3 if record[3][0] == 'swap' else 4
    return 5 if record[2][0] == 'swap' else 6


def target_term(G):
    A = {x for x in (*REST, 7) if edge(x, ROOT) in G}
    B = set((*REST, 7)) - A
    if len(A) == 1:
        return 0
    if len(A) == 2:
        both_have_two = all(sum(edge(a,b) in G for b in B) == 2 for a in A)
        return 1 if both_have_two else 2
    assert len(A) == 3
    e = sum(edge(b,c) in G for b,c in combinations(B, 2))
    assert e in (1,2)
    return 3 if e == 2 else 4


def alignment():
    V = (*REST, ROOT)
    choices = [(frozenset(s), set(combinations(s, 2)))
               for k in range(4) for s in combinations(V,k)]
    parents = [0]*7
    table = [[0]*5 for _ in parents]
    seen = set()
    for record in records():
        i = source_term(record)
        for bits in range(4):
            G = decode(record,bits)
            parents[i] += 1
            negative = [s for s,pairs in choices if len(s) == 3 and not pairs & G]
            for S,pairs in choices:
                if pairs & G or any(not (S & T) for T in negative):
                    continue
                child = G | {edge(v,7) for v in S}
                assert child not in seen
                seen.add(child)
                table[i][target_term(child)] += 1
    assert parents == [4*3,4*15*8,4*15*4,4*15*22,4*15*3,4*5*27,4*5*2]
    assert list(map(sum,zip(*table))) == [18*4*11,18*15*7,18*15*22,18*10*7,18*10*22]
    assert sum(parents) == 2812 and len(seen) == 13842
    return parents,table


if __name__ == '__main__':
    parents,table = alignment()
    for n,row in zip(parents,table):
        print(n,*row,sep=',')
    print(sum(parents),*map(sum,zip(*table)),sep=',')
