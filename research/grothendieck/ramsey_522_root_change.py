"""Exact overlap for root 7: neighbors 12 versus either 123 or 456.
Keep all fifteen old pair marks fixed. Bits 0..5 denote labels 1..6."""
from collections import Counter
from itertools import combinations

pairs=list(combinations(range(6),2))
rows=(0b000011,0b000111,0b111000)
pattern=Counter(); reasons=Counter(); misses=Counter(); degree=Counter(); edge_profile=Counter()
for mask in range(1<<len(pairs)):
    adj=[0]*6
    for j,(a,b) in enumerate(pairs):
        if mask>>j&1: adj[a]|=1<<b;adj[b]|=1<<a
    if any(adj[a]>>b&1 and adj[a]&adj[b] for a,b in pairs):continue
    ind=[0]
    for i,v in enumerate(adj):ind += [s|1<<i for s in ind if not s&v]
    if any(s.bit_count()==4 for s in ind):continue
    triples=[s for s in ind if s.bit_count()==3]
    ok=[s in ind and all(s&t for t in triples) for s in rows]
    pattern[tuple(ok)]+=1
    edge_profile[mask.bit_count(),'source']+=int(ok[0]); edge_profile[mask.bit_count(),'target']+=int(ok[1])+int(ok[2])
    if ok[0]:
        reasons[(adj[2]&3).bit_count()]+=1
        # Entry for the accept-or-reject decision for each of the four added labels.
        degree[sum(not(adj[i]&3) for i in range(2,6))]+=1
    if ok[1] and not ok[0]:
        misses[sum(not (3&t) for t in triples)]+=1
assert sum(v for k,v in pattern.items() if k[0])==sum(v*(k[1]+k[2]) for k,v in pattern.items())==522
print('old positive pairs: source, target', [(m,edge_profile[m,'source'],edge_profile[m,'target']) for m in range(16) if edge_profile[m,'source'] or edge_profile[m,'target']]); print('membership (12,123,456)',sorted(pattern.items())); print('triangle blocks',reasons,'negative witnesses',misses,'legal additions per source',degree)
