"""Search the 42 receipt in write order, without assuming a ring alignment."""
from itertools import combinations
import json
from pathlib import Path
from check_tip_bank_walk import red, sites


def masks(n, edge):
    return [sum(1<<j for j in range(n) if i!=j and edge(i,j)) for i in range(n)]

def receipt():
    rows=json.loads(Path(__file__).with_name('spoke_tip_split_42.json').read_text())['first_contacts_per_row']
    assert len(rows)==42 and all(len(r)==len(set(r)) and all(0<=i<j for i in r) for j,r in enumerate(rows))
    return masks(len(rows),lambda i,j:min(i,j) in rows[max(i,j)])


def embeddings(pattern,host,domain):
    """Injective induced embeddings. Narrow every remaining image domain by
    edge OR nonedge and distinctness at every assignment; no orbit pruning."""
    n=len(pattern);image=[None]*n
    def go(todo):
        if not todo:
            yield tuple(image);return
        v=min(todo,key=lambda x:todo[x].bit_count());possible=todo[v]
        while possible:
            b=possible&-possible;possible-=b;y=b.bit_length()-1
            rest={u:d & ~b & (host[y] if pattern[v]>>u&1 else ~host[y]) for u,d in todo.items() if u!=v}
            if all(rest.values()):
                image[v]=y;yield from go(rest)
    yield from go({i:domain for i in range(n)})


def audit():
    host=receipt();V=(1<<len(host))-1
    bank=masks(8,red); opposite=[V & ~(r|1<<i) for i,r in enumerate(host)]
    available=[]
    for p in range(len(host)):
        R={sum(1<<i for i in q) for q in embeddings(bank,host,host[p])}
        B={sum(1<<i for i in q) for q in embeddings(bank,opposite,opposite[p])}
        available.append((len(R),len(B)))
    from collections import Counter
    print('pivot bank pair counts',Counter(available),flush=True)
    if any(r and b for r,b in available):
        full=masks(len(sites),red)
        copies={sum(1<<i for i in q) for q in embeddings(full,host,V)}
        print('copies',len(copies),'disjoint pairs',sum(not (x&y) for x,y in combinations(copies,2)))
        assert not copies
    else: print('no pivot admits both required banks; no induced copy')

if __name__=='__main__':audit()
