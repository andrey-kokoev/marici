"""Test the reciprocal omission on the unmodified write, before using a host."""
from itertools import combinations
from check_mate_batch_symmetry import g,orig,H,wire_footprints
from check_pivot_preparation import pentagon_bags
h,_=wire_footprints(g,orig,(4,5));original=h[16];trial=original-{1};cs=[(set(q),b) for k,b in [(3,True),(4,False)] for q in combinations(range(16),k) if all((j in h[i])==b for i,j in combinations(q,2))]
def failed(row):return [(sorted(q),b) for q,b in cs if (q<=row if b else q.isdisjoint(row))]
print('original',failed(original),'omit',failed(trial));N=h[13];print('pivot classes',pentagon_bags(h,N));h[1].remove(16);h[16].remove(1);print('after omission',pentagon_bags(h,N))
for k in range(7):
    changes=[q for q in combinations(sorted(H),k) if not failed(trial^set(q))];
    if changes:print('minimum exterior changes',changes);break
