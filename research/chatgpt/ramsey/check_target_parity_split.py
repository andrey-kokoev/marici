"""Exploratory audit, not a forward writer. Compare the unchanged sign on
unequal-target moves. Test an old-invisible pole, then grant the true old
footprints and ask whether a common internal writer reconstructs the batch.
"""
from itertools import combinations
from marked_chain_exploratory import propose_chain
from ramsey_batch_links import wire_footprints


def audit(source, target):
    (a, b), g = source
    (l, k), h = target
    n = len(g)
    if l == k:
        print((a, b), '->', (l, k), 'diagonal; tested separately')
        return
    # Normalize unchanged sign to first, also when it is originally second.
    flip = l != a
    def normalized(graph):
        V = set(range(len(graph)))
        return [V - {i} - r if flip else set(r) for i, r in enumerate(graph)]
    old, out = normalized(g), normalized(h)
    contacts = [r & set(range(n)) for r in out[n:]]
    print((a, b), '->', (l, k), 'old-contact sizes', sorted(map(len, contacts)))
    try:
        got, trace = wire_footprints(old, contacts, (k, l) if flip else (l, k))
    except ValueError as exc:
        print('  footprint wiring rejected:', exc)
        return
    diffs = [(i,j) for i,j in combinations(range(n,len(h)),2) if (j in got[i]) != (j in out[i])]
    print('  internal mismatches', len(diffs), 'of', len(contacts)*(len(contacts)-1)//2,
          'forced/copied/default', len(trace.forced), len(trace.copies), len(trace.defaults))


if __name__ == '__main__':
    for via in ((4, 4), (3, 5)):
        stages = list(propose_chain(via))
        for s, t in zip(stages, stages[1:]): audit(s, t)
