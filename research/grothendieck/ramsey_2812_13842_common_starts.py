"""Shared starts and two reversible seven-word recodings for 703 versus 769."""
from collections import Counter
from itertools import combinations, product

from ramsey_2812_fourfold_code import REST, degree_three_records, degree_two_records, pentagon_pair

WORDS = set(product(range(3), repeat=2)) - {(0,0),(1,1)}
NONPATH = ('matching-single','matching-cross','square-single','exception')


def pair_start(u,j):
    return frozenset(pentagon_pair(u,j) if j<2 else (u,6))


def split_start(u,b):
    on_star_side = frozenset((*pentagon_pair(u,b),6))
    return on_star_side, frozenset(REST)-on_star_side


def matching_start(u,j):
    clockwise = [pentagon_pair(u,0)[1]]
    for _ in range(3):
        clockwise.append(pentagon_pair(clockwise[-1],0)[1])
    first = frozenset((clockwise[0],clockwise[j+1]))
    return frozenset((first,frozenset(clockwise)-first))


def pair_word(record):
    if isinstance(record,str):
        b,c = divmod(NONPATH.index(record),2)
        return (2,c) if b==0 else (c,2)
    assert record[0]=='equal'
    return ((2,2),(0,1),(1,0))[record[1]]


def pair_read(word):
    if word.count(2)==1:
        b = word.index(2)
        return NONPATH[2*b+word[1-b]]
    return 'equal',((2,2),(0,1),(1,0)).index(word)


def split_word(record):
    if record==('equal',0):
        return (2,2)
    kind,positive,x,y=record
    assert kind=='swap' and positive
    if (x|y).bit_count()==2:
        distinguished = 7^(x|y)
        t = distinguished.bit_length()-1
        return ((t+1)%3,(t+2)%3)
    singleton = x if x.bit_count()==1 else y
    t = singleton.bit_length()-1
    return ((t+2)%3,(t+1)%3)


def split_read(word):
    if word==(2,2):
        return ('equal',0)
    t, = set(range(3))-set(word)
    x,y = (tuple(1<<i for i in word) if word==((t+1)%3,(t+2)%3)
           else (1<<t,7^(1<<t)))
    return 'swap',1,*sorted((x,y))


def edge_and_isolate_finishes():
    representatives = set()
    for rows in product((0,1,2,4,5,6),repeat=3):
        x,y,z = rows
        if x|y|z!=7 or any(sum(bool(r&t) for r in rows)<2 for t in (5,6)):
            continue
        orbit = {rows[i:]+rows[:i] for i in range(3)}
        assert len(orbit)==3
        representatives.add(min(orbit))
    return Counter(sum(bool(r&4) for r in s) for s in representatives)


if __name__=='__main__':
    P = list(product(REST,range(3)))
    assert {pair_start(*s) for s in P}=={frozenset(p) for p in combinations(range(1,7),2)}
    assert len({(u,matching_start(u,j)) for u,j in P})==15
    assert {split_start(u,b)[0] for u,b in product(REST,(0,1))}=={
        frozenset((*p,6)) for p in combinations(REST,2)}
    two = list(degree_two_records())
    three = list(degree_three_records())
    domain = [*NONPATH,*(r for r in two if r[0]=='equal')]
    assert {pair_word(r) for r in domain}==WORDS and all(pair_read(pair_word(r))==r for r in domain)
    domain = [r for r in three if r==('equal',0) or r[:2]==('swap',1)]
    assert {split_word(r) for r in domain}==WORDS and all(split_read(split_word(r))==r for r in domain)
    assert Counter(r[1] for r in two if r[0]=='swap')=={0:13,1:9}
    assert sum(r[:2]==('swap',0) for r in three)==21
    assert edge_and_isolate_finishes()=={1:6,2:12,3:4}
    print('Shared starts and both seven-word maps verified; twenty-two cases counted separately.')
