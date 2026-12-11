# First nonzero cover cells: one label gives all children; two labels need not

Let $m(k)$ be the minimum order of a triangle-free graph with minimum vertex cover size $k$. Its independence number is $m(k)-k$. Deleting a vertex in a minimum cover reduces the cover size by one. Adding a disjoint edge raises it by one. Hence $m(k+1)-m(k)$ is 1 or 2. A one-label move occurs exactly when a smallest parent admits an independent set that meets all its maximum independent sets. Add the new vertex with that set as its neighborhood. Conversely, deleting a vertex in a minimum cover of a smallest child yields such a parent in the one-label case. This criterion decides *existence*. The following tests distinguish existence from generating every boundary filling.

## Seven to eight: classification without an eight-label catalogue

The pentagon gives $m(3)=5$ and has no independent transversal of its five maximum pairs. It is the only triangle-free graph on five labels with independence number two: each vertex has degree at most two, and at most two nonneighbors, since two nonadjacent nonneighbors would extend it to an independent triple. Thus $m(4)=7$ (take the pentagon plus one edge). At seven labels the four-cover parents have independence number three. Such a graph cannot be bipartite. Its shortest odd cycle is induced: it is the whole $C_7$, or it is a pentagon. In the latter case attach two named vertices $x,y$ to a pentagon in cyclic order $0,1,2,3,4$. Each old support is independent; if $xy$ is an edge the two supports must be disjoint. Keep graphs of independence number three and remove duplicate isomorphic presentations. This short construction gives all nine parent classes.

For the next vertex, its independent support $S$ must leave a graph of independence number at most two. If $|S|=2$, that residual graph must be the pentagon; if $|S|=3$, it must be two disjoint edges, a four-vertex path, or a four-cycle. Smaller supports leave at least six vertices, which is impossible by the triangle/independent-triple bound. Larger supports do not exist on these parents. Thus **pentagon or one of three four-vertex residuals** is a local criterion on the parent. The following table gives every passing support, not just an orbit count. All eight pentagon representatives shown have $xy$ positive (allow both signs when generating the parents). A dash means no support. The integer in parentheses is the resulting child edge count.

| Neighbors of $x$ on the pentagon | Neighbors of $y$ | Labeled parents | Passing support for the new vertex |
|---|---|---:|---|
| none | none | 252 | — |
| none | 0 | 2,520 | $\{1,4,x\}$ (10) |
| none | 0,2 | 2,520 | $\{1,x\}$ (10); $\{1,3,x\},\{1,4,x\}$ (11) |
| 0 | 1 | 2,520 | — |
| 0 | 2 | 1,260 | $\{1,3,x\},\{1,4,y\}$ (11) |
| 0 | 1,3 | 2,520 | $\{2,x\}$ (11); $\{2,4,x\}$ (12) |
| 0 | 1,4 | 1,260 | — |
| 0,2 | 1,3 | 630 | — |
| whole $C_7$ | — | 360 | — |

Four parent shapes pass. The outputs form three classes, distinguished here by 10, 11, or 12 edges. Multiplying each parent row by its number of passing supports into a column gives **5,040, 10,080, and 2,520** labeled children, respectively. These are all eight-label five-cover fillings, so $m(5)=8$. For fixed labels the newest label determines a unique parent; we are not counting choices of an embedded pentagon in the child.

## Eight to ten: a counterexample to iteration on the previous boundary alone

A nine-label triangle-free graph with independence number at most three would have all degrees at most three. At a vertex its nonneighbors must have independence number at most two, hence there are at most five of them. Every degree must then be at least three. A cubic graph cannot have nine vertices. Thus none of the three eight-label parents can make the next move in one label. A disjoint edge proves $m(6)=10$.

But **two disjoint pentagons** are also a ten-label six-cover filling. Its eight-vertex subsets split 5+3 or 4+4 between the two cycles; each side still contains an independent pair. No eight-subset can have independence number three. This child is unreachable by *any* two additions retaining an eight-label boundary parent, even if the new edge and its contacts are chosen freely. Among all 313 ten-label shapes, 197 contain an eight-label boundary parent (441,844,200 labeled graphs); 116 do not (219,821,364 labeled graphs). So the step-size rule alone cannot generate the next family.

## A smaller retained core and a count for the two-label move

Every admissible ten-label graph does contain an induced **pentagon**. Here is a finite proof independent of the ten-label shape catalogue. If there were no pentagon, a shortest odd cycle would be an induced $C_7$ or $C_9$ (a bipartition would have a side of size at least five). From the named cycle try every legal independent support for each remaining vertex. It must hit each old independent four-set, and must not contain both ends of a simple three-edge path: otherwise the new vertex closes a pentagon. Starting from $C_7$ the surviving counts of named extensions are 15, 141, then 0. From $C_9$ there are 0 at the first step. Prefix pruning is sound since all three forbidden configurations persist in supergraphs. The degree-three-path rule is in addition to, not a replacement for, triangle exclusion.

This supplies a ten-label constructor **without any eight- or nine-label parent catalogue**. Fix the marked pentagon $C$. Choose a triangle-free nonempty graph $B$ on the other five labels. Give each $i\in B$ one of the 11 independent supports $S_i$ in $C$. An edge $ij$ in $B$ requires disjoint supports. For independent triples in $B$, the pentagon vertices missed by all three must form a clique (empty, a singleton, or one edge). Independent four-sets in $B$ must cover the whole pentagon by their supports. These tests are sufficient: an independent set using at most two vertices of $B$ takes at most two more in $C$. The empty five-vertex $B$ would itself be an independent five, so exclude it.

For each valid labeled tuple let $q$ count its induced pentagons. With $A_q$ the number of such tuples on one fixed labeled pentagon and five fixed exterior labels, the total is

$$N=\binom{10}{5}\,12\sum_q A_q/q=661665564.$$

The 12 counts the cycles on five fixed labels. The [counter](ramsey_boundary_pentagon.cpp) sums over just the 13 allowed exterior shapes with their labeling weights. It computes $q$ by $\operatorname{tr}(A^5)/10$; on a triangle-free graph every closed walk of length five goes around a simple pentagon. For duplicate-free generation, use the same support choices and emit only when the marked pentagon has the first vertex set in label order. The formula has positive rational summands; the constructor does not emit fractional weights. The cross-check agrees at **each** pentagon multiplicity, not just in total. Every output has at least two pentagons, but they do not have to be disjoint.

## Can the recovered family feed the next move?

Yes on the next three one-label moves. Starting with the complete ten-label family, extend by an independent support hitting every independent four-set. To run the existence and orbit-count check it suffices to add a vertex of minimum final degree last, then remove isomorphic duplicates. Deleting such a vertex always gives a parent with independence number at most four. The complete orders 11, 12, 13 give 105, 12, 1 shapes respectively, and order 14 gives none. In particular $m(7),m(8),m(9),m(10)=11,12,13,15$. The last existence assertion adds a disjoint edge to the 13-label graph; it does **not** classify the whole order-15 family. There is also a **single pentagon formula for this entire band**, not a different choice of core at each order. For any $L\ge10$ with independence bound four, every induced ten-label subset already contains a pentagon. In the ten-label formula replace $\binom{10}{5}$ by $\binom{L}{5}$ and let $B$ run over labeled admissible graphs on $L-5$ vertices. The same 11 supports and the same edge, triple and four-set tests are necessary and sufficient. Use the same first-pentagon convention for construction. Thus the only graph input to the sum is five orders smaller. The pentagon counter evaluates this formula separately at 10 through 14 and agrees with one-label generation at every pentagon multiplicity. At 13 labels the single shape has 52 pentagons. At 14 the degree window alone is empty: the nonneighbors of each vertex have independence number at most three, hence number at most eight, so the degree would have to be at least five but at most four. No claim that pentagons suffice in every subsequent column follows.

**Replay** (Linux/WSL, in this directory):

```
g++ -O3 -std=c++17 ramsey_boundary_pentagon.cpp -o /tmp/ramsey-boundary-pentagon
python3 ramsey_first_nonzero_boundary.py --pentagon-exe /tmp/ramsey-boundary-pentagon
```

[Boundary and support checker](ramsey_first_nonzero_boundary.py). The seven- and eight-label construction, cycle obstruction and ten-label generation run before reading the stored shape table. An independent forward generation from the empty graph supplies the ten-label shape list and the retained-eight test. Only afterward are the seven/eight/nine results compared with the stored catalogue and the ten-label mass with the factor table. These are finite construction and completeness checks, not new Ramsey thresholds or a general recurrence on boundary populations.
