"""Run with the compiled check_diagonal_retention executable as argument."""
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations
from subprocess import check_output
from sys import argv
from check_diagonal_55_filter import family
from search_r55_catalogue_extension import DATA


def catalogue(exe):
    lines = DATA.read_bytes().splitlines()
    def batch(i):
        out = check_output([exe,'--rows'],input=b'\n'.join(lines[i:i+41]))
        return [set(map(int,line.split()[1].split(b','))) for line in out.splitlines()]
    with ThreadPoolExecutor(8) as pool:
        hosts = sum(pool.map(batch, range(0,len(lines),41)),[])
    assert len(hosts)==len(lines)==328 and all(hosts)
    return hosts


def audit(hosts):
    seed = {i:{(i-1)%5,(i+1)%5} for i in range(5)}
    ref = family(seed,(0,1))[1]
    base = (*range(8),8,15)
    def edge(i,j): return int(base[j] in ref[base[i]])
    # All embeddings, not just the original labeling. The [4,4] 17 is unique.
    def images(p):
        if len(p)==10:
            for v in set(ref)-set(p):
                yield sum(1<<i for i,w in enumerate(p) if w in ref[v])
            return
        for v in set(ref)-set(p):
            if all((w in ref[v])==edge(len(p),i) for i,w in enumerate(p)):
                yield from images((*p,v))
    upper = set(images(()))
    support = Counter(x for host in hosts for x in host)
    classes = defaultdict(list)
    def bit(i):return (x>>i)&1
    for x in range(1024):
        if any(bit(i)==bit(j)==bit(k)==edge(i,j)==edge(i,k)==edge(j,k)
               for i,j,k in combinations(range(10),3)):continue
        key = ('A' if x in support else 'B') if x in upper else ('C' if x in support else 'D')
        cost = tuple(sum(bit(i)==bit(j)==edge(i,j)==c for i,j in combinations(range(10),2)) for c in (1,0))
        classes[key].append((x,cost))
    assert upper|set(support) <= {x for group in classes.values() for x,_ in group}
    for key in 'ABCD':
        group=classes[key]
        print(key,len(group),'loss',sorted(Counter(sum(t) for _,t in group).items()),'hosts',sum(bool(h & {x for x,_ in group}) for h in hosts))
        if key!='D':print([(x,x.bit_count(),t,support[x]) for x,t in group])
    print('per host',Counter((len(h&upper),len(h-upper)) for h in hosts))


if __name__=='__main__':
    audit(catalogue(argv[1]))
