"""Run with python -B -m unittest test_ramsey_matrix_layout in this directory."""
import unittest
from contextlib import redirect_stdout
from io import StringIO
from itertools import permutations, combinations

from ramsey_matrix_layout import Layout, by_label
from check_shared_two_arm_rule import grow as two_arm
from check_segment_forest_growth import pack
from check_segment_retention import parent, retain
from check_segment_core_capacity import grow, masks
from check_longest_segment_growth import paths, stage
from check_longest_periodic_segment import longest, trial
from check_diagonal_segment_chain import choose
from check_path_first_selection import red_path


def display(graph, rows, columns):
    layout = Layout(tuple(rows), tuple(columns))
    view = []
    for v in rows:
        row = graph[v]
        if isinstance(row, int):
            view.append(sum(1 << j for j, w in enumerate(columns) if row >> w & 1))
        else:
            view.append({j for j, w in enumerate(columns) if w in row})
    return view, layout


class PlacementTests(unittest.TestCase):
    def test_all_pentagon_cuts(self):
        pent, _ = two_arm([{1}, {0}]); expected = two_arm(pent)
        orders = [p for p in permutations(range(5)) if p.index(0) < p.index(1)]
        for r in orders:
            for c in orders:
                view, layout = display(pent, r, c)
                self.assertEqual(two_arm(view, layout=layout), expected)

    def test_eight_to_thirteen(self):
        pent = stage([2, 1], 3)[0]
        path = min(p for p in paths(pent, 31) if len(p) == 3)
        core = grow(pent, masks(path)); expected = pack(core, 5, True)
        self.assertEqual(len(expected[0]), 13)
        for gaps in combinations(range(8), 3):
            for new in permutations((5, 6, 7)):
                old = iter(range(5)); order = tuple(new[gaps.index(i)] if i in gaps else next(old) for i in range(8))
                for cols in (order, order[::-1]):
                    view, layout = display(core, order, cols)
                    self.assertEqual(pack(view, 5, True, layout=layout), expected)

    def test_repair_and_paths(self):
        g = parent(); n = len(g); order = tuple(range(n)); cols = order[::2]+order[1::2]
        view, layout = display(g, order[::-1], cols)
        for fn in (longest, red_path):
            self.assertEqual(fn(view, layout=layout), fn(g))
        self.assertEqual(retain(view, order[1:], layout=layout), retain(g, order[1:]))
        with redirect_stdout(StringIO()):
            expected = choose(g, 6)
            self.assertEqual(len(expected), 17)
            self.assertEqual(choose(view, 6, layout=layout), expected)
        small = [2, 1]; view, layout = display(small, (1, 0), (0, 1))
        with redirect_stdout(StringIO()):
            self.assertEqual(trial(view, 3, layout=layout), trial(small, 3))

    def test_invalid_layout(self):
        for cols in ((0, 0), (1,), (0, 2)):
            with self.assertRaises(ValueError): Layout((0, 1), cols)
        with self.assertRaises(ValueError): by_label([0], Layout((0, 1), (1, 0)))


if __name__ == '__main__': unittest.main()
