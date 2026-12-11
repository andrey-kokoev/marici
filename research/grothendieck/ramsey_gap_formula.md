# A gap formula indexed by strict changes, not by history length

**Input.** For cover size $k$, give the $k+1$ nonnegative increase gaps $g_0,\ldots,g_k$ in the word $I^{g_0}SI^{g_1}\cdots SI^{g_k}$. The [final-cover constructor](ramsey_final_cover_automaton.md) marks the lexicographically first final minimum cover. Its outside actions select independent neighbor types in the cover graph $H$. Retain a hit count for each nonempty independent test $T$ up to $|T|+1$. After saturation, no new order flag is needed for that test. This change preserves acceptance and all prefix grades.

**Which choices can repeat?** Call a test live when its hit count is at most $|T|$. An outside type can repeat without changing state iff it misses the union of the live tests. Thus the repeat count $d$ is the number of independent subsets of the graph induced by the remaining cover positions. It includes the empty type. The live union can only shrink, so these counts never decrease along a path. Revealing a cover vertex is always a strict change, even if its letter is I. Every S is strict.

**Finite bound.** Charge a strict outside action to a vertex where it hits a live test $T$. That vertex has received at most $|T|\le k$ hits so far and now receives another. Each of the $k$ vertices can be charged at most $k+1$ times. Along with $k$ cover reveals this bounds the number of strict actions by $k(k+2)$ independently of the gaps: 8 for two stays and 24 for four. Arbitrarily many other labels are handled by powers, not by advancing a transition once per label.

**Formula and construction.** Delete the self-loops of an accepted path to obtain its strict action sequence. In gap $i$, let $p_i$ be the number of strict I actions. Record the repeat counts at the $p_i+1$ states in that gap as $D_i=(d_{i0},\ldots,d_{ip_i})$. Group strict paths with the same tuple of lists and call their multiplicity $m_D$. The joint formula is

$$ N(g_0,\ldots,g_k)=\sum_D m_D\prod_{i=0}^k [z^{g_i-p_i}]\prod_{d\in D_i}(1-dz)^{-1}. $$

A negative index gives zero. These are positive construction terms: choose a strict path in the group; distribute $g_i-p_i$ repeat slots among its states; in each slot choose one of the $d$ named actions at that state. The full state path and its strict subsequence are uniquely determined by the graph. Rate lists preserve counts, not the names of actions: use the actual strict path to construct. For a large coefficient index the checker evaluates the fixed denominator recurrence by binary powering. Example: a gap with rates $(1,2)$ has one strict increase; the factor is $2^g-1$ (including zero at $g=0$).

The [enumerator](ramsey_gap_skeleton.cpp) obtains $m_D$ by traversing only strict actions with the supplied length bound. It never iterates through the requested repeat lengths. Removing a loop cannot prevent later acceptance. The pruning checks whether the remaining *strict* outside slots suffice to hit each deficient test; no loop can hit a live test. Enumerating through $k(k+2)$ is an exact finite specification at all lengths. Enumerating through $L$ already suffices for any input of total word length at most $L$.

**Collection results.**

| Cover size | Strict length bound run | Distinct positive list tuples | Scope |
|---:|---:|---:|---|
| 2 | 8 | 71 | Complete for arbitrary gaps; no accepting strict path needed all 8 actions. |
| 4 | 9 | 5,843 | 7 of strict length 7, 386 of length 8, 5,450 of length 9. A lower bound for the full positive collection under this rule; not a lower bound on signed formulas or other constructions. |

Summing over all gap positions corresponds to using one common length variable and multiplying each list tuple by $z^{\sum p_i+k}$ before taking its denominator. For two stays, the checker compares the resulting rational series with the known six-term total at enough orders to exceed the degree of a common denominator (both rational functions are proper). This checks equality for all orders. For four stays, summation counts the same uniquely marked graphs as the [26-term total](ramsey_strip_egf.md) by construction. The numerical comparison of collected gap terms with that total was made at orders eight and nine only. On those orders every individual history, including the zeros, was checked against independent order counts. The two cases have 23 and 53 nonzero four-stay histories and totals 2,710,977 and 164,629,755.

**Shorter signed formulas for a long final gap.** The [explicit tail table](ramsey_four_stay_gap_tails.json) covers all 53 feasible prefixes whose fourth stay occurs by order nine and whose last letter is that stay. For the prefix key $u$, its list of pairs $(b,w)$ gives $N(u I^g)=\sum_b w b^g$ for every $g\ge0$. To compute the list, weight each final prefix shape by its labeled history count. All $g$ added labels must be mutually independent and miss a common old maximum independent set. Inclusion–exclusion on those old maxima gives powers of the allowed support counts. This is a special-purpose collection, not a substitute for the general five-gap formula; its signed terms are not disjoint constructor choices. The checker also tests all these tails through order ten by counting legal supports on the nine-label parents. For example, $I^3S^4I^g$ gives 2,484, 65,268 and 1,122,660 at $g=0,1,2$.

**Replay** (Linux/WSL, in this directory):

```
g++ -O3 -std=c++17 ramsey_gap_skeleton.cpp -o /tmp/ramsey-gap
python3 ramsey_gap_formula.py /tmp/ramsey-gap
```

[Complete two-stay list](ramsey_two_stay_gap_terms.txt). The checker regenerates the length-nine four-stay collection rather than storing it. No full 24-action collection or minimal five-gap formula is claimed.
