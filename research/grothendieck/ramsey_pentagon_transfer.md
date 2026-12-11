# The pentagon transfers to independence bound five

**Result.** Every triangle-free graph of independence number at most five on **13 or more** vertices contains an induced pentagon. Twelve is attainable without one. In particular the same anchor as in the [bound-four construction](ramsey_first_nonzero_boundary.md) is compulsory in the 15-label first cell for cover size ten. The shifted support rule gives the labeled counts at 15, 16, and 17 directly from graphs five orders smaller. It recovers a complete set of seven terminal 17-label shapes and hence excludes 18.

## Short proof for the requested order 15

From the previous bound-four obstruction, a triangle-free, pentagon-free graph with independence number at most four has at most nine vertices. Suppose a pentagon-free candidate at 15 had independence number at most five. For *every* vertex its nonneighbors have independence number at most four (they could take the vertex), so there are at most nine of them. Its neighborhood is independent, so its degree is at most five. Thus every degree must equal five. The degree sum would be 75, impossible. This proves the transfer at 15 without generating a single 15-label graph.

More generally, if $f(t)$ is the maximum pentagon-free order under triangle exclusion and independence bound $t$, the same partition gives $f(t)\le1+t+f(t-1)$. Equality requires a $t$-regular graph. This bound need not be sharp.

## Sharp onset: the separate odd-cycle check

A bipartite graph on 13 labels has an independent seven-set. A shortest odd cycle is induced. Without triangles or pentagons its only possible lengths are 7, 9, and 11: a longer induced odd cycle alone supplies an independent six-set. Start from each cyclic graph. Extend by an independent support that hits every old independent five-set, and forbid both ends of any simple old three-edge path in the support. These tests forbid, respectively, a new triangle, independent six, and pentagon. Test all supports; keep one graph per isomorphism class at each order. The cycle need not stay marked because the future tests are graph-invariant. Prefix pruning is safe since none of the forbidden configurations disappears on extension.

| Starting cycle | Subsequent numbers of shapes, starting at the cycle order |
|---|---|
| $C_7$ | 1, 3, 21, 92, 277, 9, 0 |
| $C_9$ | 1, 5, 33, 3, 0 |
| $C_{11}$ | 1, 0 |

The branches overlap. Their union at twelve has 9 shapes. They have 31 legal single-vertex supports in total if pentagons are permitted (one count for each support on each shape representative). Direct five-set inspection finds a new pentagon in every one of the 31 children.

For a simple sharpness witness, take a 12-cycle plus its six antipodal edges. The only independent six-sets of the bare cycle are its two alternating classes, both destroyed by antipodal edges. For instance $\{0,2,4,7,9\}$ remains independent. Any odd closed walk of length three or five needs an odd number of antipodal steps (the number of rim steps must be even). Those steps contribute 6 modulo 12, which at most four remaining unit steps cannot cancel. Thus the example has neither a triangle nor a pentagon. This proves $f(5)=12$ with the branch exclusion above. It also yields $f(6)\le19$: at independence bound six a pentagon is compulsory from order 20 on, although that upper bound is not asserted sharp.

## The transferred constructor

Fix a labeled pentagon $C$ and an exterior graph $B$ on the other $n-5$ labels. Require $B$ triangle-free with $\alpha(B)\le5$. In the original orientation each outside vertex chooses one of the **same 11** independent subsets of $C$; adjacent outside vertices need disjoint choices. An independent four-set of $B$ must leave at most a clique in $C$ uncovered, and an independent five-set must cover all of $C$. These replace the triple and four-set tests at bound four. No smaller exterior set can combine with at most two pentagon vertices to form a six-set.

For evaluation it is convenient to choose the *columns* of the incidence table. Each of the five cycle vertices chooses an independent exterior support $P_i$. The following tests are necessary and sufficient:

1. Every $P_i$ hits every independent five-set of $B$.
2. For adjacent $i,j$ on the cycle, $P_i\cap P_j=\varnothing$.
3. For nonadjacent $i,j$ on the cycle, $P_i\cup P_j$ hits every independent four-set of $B$.

Thus construction is by five support choices with unary and pair tests. Each $P_i$ has size at most three since its vertex already has two neighbors and degree at most five. Further degree pruning uses only the previously checked bound-four maximum order 13: the final minimum degree is at least $n-14$. Each exterior vertex can take at most two independent pentagon neighbors, so before gluing its degree must be at least $n-16$.

Let $q$ be the number of pentagons in the completed graph and $\ell(B)=(n-5)!/|\mathrm{Aut}(B)|$. For $n\ge13$ the exact finite sum is

$$N(n)=12\binom n5\sum_{[B]}\ell(B)\sum_{(P_0,\ldots,P_4)\ \mathrm{legal}}\frac1q.$$

The outer factor chooses a labeled cycle. Each completed graph has exactly $q$ possible markings. For disjoint construction on named labels, use the same legal choices and emit only when the marked cycle has the first vertex set in label order. For counting, the implementation combines dihedral orbits of the five supports with their exact multiplicities. It obtains $q$ from length-three paths and common neighbors; triangle exclusion makes each such closed five-walk a pentagon. This is not a count of construction records.

## Output and checks

| Final labels | Productive exterior shapes | Labeled fillings | Range of $q$ |
|---:|---:|---:|---:|
| 15 | 4,477 | 82,000,587,092,054,400 | 21–132 |
| 16 | 5,262 | 47,275,926,432,134,400 | 48–192 |
| 17 | 184 | 1,289,366,926,848,000 | 125–160 |
| 18 | — | 0 | — |

`geng` enumerated triangle-free **exteriors only** on 10, 11, and 12 labels. The support counter rejects exterior independence number above five. It saves counts by $q$ and one named construction per productive exterior. At 17 those saved witnesses include seven distinct shapes, and their labeling counts already sum to the full calculated mass. Thus these shapes exhaust the layer without importing the target catalogue. None has an independent new support meeting all maximum independent sets, so none can extend at bound five. Every possible filling on 18 would give a filling on 17 on deletion. This recovers the known stop, not a new Ramsey value.

Only after construction and this exhaustion check were the totals compared to the saved factor table. The counts also matched the independent 16- and 17-label catalogues separately at each pentagon multiplicity. The calculation gives a finite sum for the band and an explicit constructor; it does not claim the sum is minimal or that its cost is independent of the exterior catalogue.

**Replay** (Linux/WSL): `bash research/grothendieck/ramsey_bound_five_replay.sh`. Requires `g++`, Python 3, and nauty `geng` (`GENG` can name the executable). [Odd-cycle falsifier](ramsey_pentagon_transfer.py) · [Support counter](ramsey_bound_five_pentagon.cpp) · [Independent checks](ramsey_bound_five_count.py) · [Exact multiplicity counts and graph6 witnesses](ramsey_bound_five_counts.json).
