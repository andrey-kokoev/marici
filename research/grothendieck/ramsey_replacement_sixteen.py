"""Audit the two rounds of positive lift certificates at order 16."""
from pathlib import Path
from collections import Counter
from ramsey_replacement_fifteen import verify
import sys


def pairs(path):
    return {tuple(map(int,l.split())) for l in path.read_text().splitlines()}


def check(expected, paths):
    seen=set();sizes=Counter()
    for path in paths:
        with path.open() as f:
            for line in f:
                a,b,g,s,t,q=line.split();x,y,n=verify(g,int(s),int(t),int(q),target=16)
                assert (x,y)==(int(a),int(b)) and (x,y) not in seen
                seen.add((x,y));sizes[n]+=1
    assert seen==expected
    print(len(seen),'checked witnesses; order counts:',sorted(sizes.items()),flush=True)


if __name__=='__main__':
    d=Path(sys.argv[1]);check(pairs(d/'holes'),[d/'w0',d/'w2'])
    targets=set().union(*(pairs(d/'ex'/f'r{j}') for j in range(128)))
    assert all(any(l.startswith('>Z') for l in (d/'ex'/f'log{j}').read_text().splitlines()) for j in range(128))
    check(targets,[d/'wlast']);print('last pairs:',sorted(targets))
