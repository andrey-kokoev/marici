"""A four-site complement switch preserves overlap sizes but cannot split (3,4) feasibility."""
from itertools import combinations

X = frozenset(range(9))
S = frozenset(range(4))
blocks = [frozenset(t) for r in (3, 4) for t in combinations(X, r)
          if len(S.intersection(t)) in (0, 2, 4)]

def switch(t):
    return t ^ S if len(t & S) == 2 else t

assert all(len(a & b) == len(switch(a) & switch(b)) for a,b in combinations(blocks, 2))
# Inside S set true, across its boundary set false. Every demand touching S
# has a witness of the correct color that does not depend on an outside pair.
for b in blocks:
    if b & S:
        assert any((len(S.intersection(p)) == 1 if len(b) == 3 else set(p) <= S)
                   for p in combinations(b, 2))
print(len(blocks), 'eligible blocks;', sum(bool(b & S) for b in blocks),
      'automatically satisfied; outside demands unchanged')
