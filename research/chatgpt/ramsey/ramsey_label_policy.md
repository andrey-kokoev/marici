# Construction labels and display positions

The constructors use two orders. Construction labels identify vertices in the current stage. Display positions specify where a matrix places those vertices. A change of display must not change a write.

The canonical pair → pentagon → two-arm eight implementation is [ramsey_forward_constructor.py](ramsey_forward_constructor.py). The [chain check](check_forward_5_8_13.py) verifies its prefixes and a separate embedding into order 13. The pair-indexed attachment is a different rule.

## Input and output

The initial red pair has labels 0 and 1. A normal growth step keeps the old labels, then assigns new labels in the declared order (root, then arms for root-and-arm gluing). The raw kernel input is a graph in construction-label order on both axes. The raw output uses that order too. Do not pass a reordered raw matrix as if it were in label order.

For displayed input, use `Layout(rows, columns)` from `ramsey_matrix_layout.py`. Each axis lists its construction labels in display order. A bit or set entry in the input row refers to a column position. Pass `layout=layout` to the constructor. It converts both axes before it selects any vertex. A root argument, pool mask, arm mask or retention list always names construction labels. Example: `grow(displayed_rows, start=0, layout=Layout((2,0,1), (1,2,0)))` starts at vertex 0, not at the first row or the first column.

In a repair step, `retain` maps the supplied old labels to consecutive new coordinates in the order of its retention list. The square chain keeps the relative order of surviving labels. Its repair and diagonal indices refer to the retained core. Use the omission and retention map to compare identities across that step. Ring reconstruction starts a new cyclic coordinate system. The matched paths specify the claimed correspondence; the two whole matrices need not have the same vertices.

## Tie rules

- Two arms: start at label 0 unless a root is supplied. Visit same-level neighbors in construction-label order as they enter the queue. Test arm 0 before arm 1.
- Path parent: take the least labeled three-vertex path in the path list. Packing: after the structural scores, compare the two numeric support masks in construction-label order.
- Square repair: retain the published budget and path-length priorities. On a tie compare omission, the two diagonals, repair and orientation in construction coordinates.
- Periodic construction: use the least path in construction-label order among longest paths. At the same size and score, use the least offset tuple. On an order tie between the periodic and square runs, keep the square.
- Path-first comparison: at equal path length and size, prefer the square, then compare output row masks and path in construction coordinates.
- Frame constructor: the root, role, phase and direction of rotation are marks of the frame. Moving a row does not change these marks. Tied edge orbits use their sorted frame-coordinate lists.
- Full extension tree: for a displayed example use the least trace in construction labels. The maximum uses all children.

These policies separate labels from display. They do not prove that different construction labels, marks or policies preserve a maximum. Search and repair steps remain search and repair steps.
