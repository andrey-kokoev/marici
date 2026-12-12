"""Recover induced parents on the diagonal route without site order or a write log."""
from itertools import combinations
from check_flag_square_entry import entry_row


def regular_parents(g, fixed=()):
    fixed = set(fixed)
    for more in combinations(set(g) - fixed, 17 - len(fixed)):
        p = fixed.union(more)
        if all(len(g[v] & p) == 8 for v in p):
            yield p


def eights(g, mark=()):
    for extra in combinations(set(g) - set(mark), 8 - len(mark)):
        p = set(mark).union(extra)
        corners = {i for i in p if len(g[i] & p) == 3}
        spokes = p - corners
        if len(corners) != 4 or (mark and (mark[0] not in corners or mark[1] not in spokes)):
            continue
        if any(len(g[i] & spokes) != 1 or len(g[i] & corners) != (2 if i in corners else 1) for i in p):
            continue
        outside = [g[i] & p for i in set(g) - p]
        if spokes in outside and sorted(map(len, outside)) == [4] + [5] * 8:
            yield p


def unique(candidates):
    first = next(candidates, None)
    if first is None or next(candidates, None) is not None:
        raise ValueError('Expected exactly one diagonal parent')
    return first


def recover_tag(g, mark, eight):
    """Read the orientation of the square lift before discarding its outside rows."""
    tail, head = mark
    corners = {v for v in eight if len(g[v] & eight) == 3}
    # Each corner has one outside row that meets the other three corners.
    # Of the two corners next to the tail, only one has a row that misses the head.
    rows = {c: unique(v for v in set(g) - eight if g[v] & corners == corners - {c})
            for c in corners & g[tail]}
    corner = unique(c for c, v in rows.items() if head not in g[v])
    return unique(iter((g[corner] & eight) - corners))


def entry_marks(g, h, *, predict=entry_row):
    """Compare predicted first rows with all outside contacts, without ordering the batch."""
    sites = list(h)
    index = {v: i for i, v in enumerate(sites)}
    def dense(vertices):
        return {index[v] for v in vertices}
    source = [dense(h[v]) for v in sites]
    actual = [dense(g[v] & set(h)) for v in set(g) - set(h)]
    for eight in eights(h):
        for tail in eight:
            if len(h[tail] & eight) != 3:
                continue
            for head in h[tail] & eight:
                if len(h[head] & eight) != 2:
                    continue
                mark = tail, head
                tag = recover_tag(h, mark, eight)
                five = eight - {tag} - h[tag]
                row, _ = predict(source, dense(five), dense(eight), (4, 4))
                if row in actual:
                    yield mark


def unmarked_parent(g):
    """Read the mark before discarding the seven outside sites."""
    if len(g) != 24:
        raise ValueError('Expected a 24-site diagonal graph')
    keep = unique(regular_parents(g))
    h = {v: g[v] & keep for v in g if v in keep}
    return h, unique(entry_marks(g, h))


def parent(g, mark, tag=None):
    """Return the induced graph and its tag. Site labels need only be hashable."""
    if mark[1] not in g.get(mark[0], ()):
        raise ValueError('Missing or invalid mark')
    if len(g) == 24:
        keep = unique(regular_parents(g))
    elif len(g) == 17:
        keep = unique(eights(g, mark))
        recovered = recover_tag(g, mark, keep)
        if tag is not None and tag != recovered:
            raise ValueError('Tag conflicts with the square lift')
        tag = recovered
    elif len(g) == 8:
        if tag is None or tag not in g or tag in mark:
            raise ValueError('The isolated eight needs a tag')
        keep = set(g) - {tag} - g[tag]
        if len(keep) != 5 or any(len(g[v] & keep) != 2 for v in keep):
            raise ValueError('Tag does not select a pentagon')
        tag = None
    else:
        raise ValueError('Not a diagonal return stage')
    if not set(mark) <= keep or (tag is not None and tag not in keep):
        raise ValueError('Parent lost the mark or tag')
    return {v: g[v] & keep for v in g if v in keep}, tag
