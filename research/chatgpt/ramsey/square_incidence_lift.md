# One old-contact relation for the two continuations of the square eight

Scope: the shared eight consists of four first-linked corners in a cycle, one spoke at each corner, and a first link between each pair of opposite spokes. Below, meet means first class. Keep the old vertices fixed. New names can move. This is an experimental square-specific lemma, not a global bound for `[4,5]`.

## The relation

Write `B(c)` for a pair of spokes from different old matching edges. The four rows use the four possible pairs exactly once. Row `c` avoids its own spoke. These conditions give two possible relations: a row at `c` must use the spoke opposite its own and one adjacent spoke. Thus the opposite spoke must choose one of its two incident cycle edges. Each edge can be used only once. Fixing the direction at one spoke determines the entire cycle. The directed seed edge and the earlier pentagon supply this direction, as in the arm capacity write. No continuation is tested to choose it.

## Triangle branch: necessary in ANY order-13 extension of this eight

Every vertex has degree four. Its first neighbors are pairwise second, so there are at most four. Its second neighborhood avoids a first triangle and a second four, so has at most eight vertices (the elementary nine-vertex parity argument). Thus there are at least four first neighbors. Also two vertices missing each other have at most two common first neighbors: in the eight-vertex second neighborhood of one of them, the other must have first degree at least two. Otherwise at least six vertices there miss it and induce neither a first nor a second triangle, contrary to the six-vertex triangle lemma.

Each old corner therefore meets one new vertex. Adjacent corners cannot share this vertex (first triangle); opposite corners already have two common first neighbors. This names four distinct arms, with a fifth new vertex, the pole, missing all corners. These names do not yet prescribe any link at a spoke or between new vertices.

There is one useful implication on the old square: if the pole meets a spoke, it must also meet either adjacent spoke. `triangle_pole_audit` verifies it by unit deductions from the forbidden triples and fives, with only the corner links above fixed. In detail, a meet at a spoke and a miss at an adjacent one yield a forbidden clique. This holds in both directions around the square. The two adjacent spokes are opposite each other and meet, so the required links would give a first triangle. Hence the pole misses every spoke as well. Degree four now forces it to meet all four arms. No input pole assumption is needed. Each old corner has room for one arm. The four corners need different arms (the sole-contact lemma in `check_arm_footprint_capacity.py`). Each spoke must meet at least two arms by that same lemma, and has room for at most two. Therefore each arm meets exactly two spokes: every arm has room for two in addition to its corner and the pole, and all eight places are needed. A row cannot take its own spoke or two opposite spokes (first triangle). Two arms cannot have the same spoke pair: those two spokes would miss both remaining arms and the corner of either of the first two arms. That gives a second five. Thus the arm at `c` meets exactly `{c} union B(c)` in the old graph. The empty old footprint belongs to the pole. Both orientations work; the internal star is forced. There are exactly two completions with old labels fixed, up to the names of the five new vertices.

## Diagonal branch: necessary in ANY order-17 extension of this eight

In a legal `[4,4]` graph of order 17 all degrees in either class are eight. Every same-class edge has exactly three common contacts in that class; vertices that miss have four common first contacts. The double count proving this is in `check_eight_gram_obstruction.py`; it uses no catalogue.

For each of the nine outside vertices let `c` and `u` count first contacts to old corners and spokes; let `d=c+u`. The following sums run over the nine vertices:

| sum | c | u | c² | cu | u² |
|---|---:|---:|---:|---:|---:|
| value | 20 | 24 | 52 | 48 | 68 |

For the linear sums subtract the old degrees from eight. For a quadratic sum count ordered old endpoint pairs in the indicated sets: use 8 for a repeated endpoint, 3 for a first edge, 4 for a second edge, then subtract the number of common first neighbors already in the eight.

Thus `sum(d)=44`, `sum(d²)=216`, and **`sum((d-5)²)=1`**. Exactly one outside vertex has four old contacts; all others have five. Also `sum(dc)=100=5 sum(c)`. The unique exception has `c=0`. It is a forced pole: it meets all four spokes and no corners. This conclusion needs no rotation or pole assumption.

There are four new vertices on each side of this pole. Look within either neighborhood in the pole's link class. Its local graph is triangle-free with no independent four. It contains an old matching (the spokes on the first side, the corners in the second class on the other side). Every local degree is three by the common-contact count on an edge to the pole. Each old matching vertex therefore needs two new contacts. Each new vertex can hit at most two old vertices, one per matching edge. All eight places must be used. No two new vertices can hit the same pair: they would miss each other and the two unhit old vertices, an independent four in this neighborhood. So each of the four transversal pairs is used exactly once on each side.

A new first neighbor of the pole now meets two old spokes, hence three old corners (its old degree is five). Each corner meets three such vertices: it already meets three old vertices, misses the pole, and meets two vertices on the pole's second side. Name the unique new first neighbor missing corner `i` by `P_i`. Likewise name the new second neighbor missing spoke `j` by `Q_j`: it meets two old corners and three spokes, and every spoke already meets two old vertices, the pole, and two new first neighbors of the pole.

The old spoke pair met by `P_i` **cannot include its corner's own spoke**. Otherwise `P_i`, the missed corner, and the two unhit spokes form a second four. Thus these pairs give exactly the relation `B` above.

Finally any old corner `i` and old spoke `j` need exactly three **new** common first contacts. If paired, they have none in the eight and need three; otherwise they have one there and need four in total. Of the two new first neighbors of the pole that meet `j`, the only possible loss at `i` is `P_i`. Of the two new second neighbors that meet `i`, the only possible loss at `j` is `Q_j`. Exactly one of the two losses must occur. Therefore **`Q_j` meets `i` iff `j` is NOT in `B(i)`**.

This gives the complete old footprints: the pole meets the spokes; `P_i` meets all corners except `i` and the spokes in `B(i)`; `Q_j` meets all spokes except `j` and the corners whose rows omit `j`. The writer takes this complement of the transpose directly, without using the order-17 count as a stopping signal. `test_square_incidence_lift.py` checks that the common internal writer forces all 36 remaining links. Both directions of the incidence cycle work and are reflections. Thus there are exactly two order-17 completions **relative to the fixed old vertices, up to naming new vertices**, and one up to reflection of the old frame.
