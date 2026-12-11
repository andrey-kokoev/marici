"""Convert a displayed matrix to construction-label order before a write.

At each stage the kernel uses labels 0 through n-1, not display positions.
A layout gives the construction label at each row and column position. After
removal, retain the relative label order of the remaining vertices. A ring
reconstruction starts a new coordinate system. See ramsey_label_policy.md.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Layout:
    rows: tuple
    columns: tuple

    def __post_init__(self):
        n = len(self.rows)
        for axis in (self.rows, self.columns):
            if len(axis) != n or set(axis) != set(range(n)):
                raise ValueError('Each axis must contain each construction label once.')


def by_label(graph, layout=None):
    """Return adjacency rows in label order. Preserve the set or bit-mask format.

    Without a layout, the input must already be in construction-label order.
    Each set member or set bit in a displayed row is a column position.
    """
    if layout is None:
        return graph
    if len(graph) != len(layout.rows):
        raise ValueError('The graph and the layout must have the same size.')
    out = [None] * len(graph)
    for label, row in zip(layout.rows, graph):
        if isinstance(row, int):
            if row < 0 or row >> len(graph):
                raise ValueError('Invalid column mask.')
            out[label] = sum(1 << col for j, col in enumerate(layout.columns) if row >> j & 1)
        else:
            if any(not 0 <= j < len(graph) for j in row):
                raise ValueError('Invalid column position.')
            out[label] = {layout.columns[j] for j in row}
    return out
