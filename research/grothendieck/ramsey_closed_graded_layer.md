# A finite marked formula for a graded triangle-free layer

**Scope.** The positive graph is triangle-free; grade is its independence number. This is an inclusion–exclusion formula, not a claim of a bounded-size recurrence on grade totals. Its index sets are specified without generating any parent or child graph shapes.

## One layer from no catalogue

Write $E(X)=\binom X2$ and $E(\mathcal H)=\bigcup_{X\in\mathcal H}E(X)$. Let $B_n(b)$ count labeled triangle-free graphs with grade at most $b$. For $b\ge0$ sum over $\mathcal T\subseteq\binom{[n]}3$ and $\mathcal I\subseteq\binom{[n]}{b+1}$. Discard terms with $E(\mathcal T)\cap E(\mathcal I)\ne\varnothing$. Then

$$B_n(b)=\sum_{\mathcal T,\mathcal I}(-1)^{|\mathcal T|+|\mathcal I|}\,2^{\binom n2-|E(\mathcal T)\cup E(\mathcal I)|},\qquad N_n(a)=B_n(a)-B_n(a-1).$$

Set $B_n(b)=0$ for $b<0$. Each triangle event requires three positive pairs. Each oversized independent-set event requires all pairs on its labels to be negative. Inclusion–exclusion suppresses any filling that has either kind of event. Compatible forced pairs leave exactly the indicated number of free signs.

**Permutation form.** For each isomorphism type of compatible, two-colored witness families with no unused vertices, let $v$ be its number of vertices and $e$ the number of forced pairs. Its contribution to $B_n(b)$ is

$$\frac{(n)_v}{|\mathrm{Aut}(\mathcal T,\mathcal I)|}(-1)^{|\mathcal T|+|\mathcal I|}2^{\binom n2-e}.$$

Sum over $v\le n$, including the empty family. The automorphism must preserve the two families, not merely their union of pairs. The falling factorial counts injections; division removes repeated embeddings of the same family. This form needs no catalogue of legal fillings, but the number of witness types can grow with $n$.

## Integrated dynamics: cut the same sum at an old layer

Let $V=[N]$, $V_0=[n]$; there are $d=\binom N2-\binom n2$ new pairs. Let $\mu_n(P,F)$ be the input population weight of parents containing every positive pair in $P$ and no positive pair in $F$. For a desired output, mark any required positive and negative pairs $(P_*,F_*)$, and specify any finite list of prefix caps $(j,b_j)$, $n\le j\le N$.

* The positive event family consists of triangles in $[N]$ not wholly in $[n]$ (parents are already triangle-free).
* The negative event family consists of the $(b_j+1)$-subsets of $[j]$ for all the caps. Identical events may be included just once.
* For each selected subfamily of each kind, set $P=P_*\cup E(\mathcal T)$, $F=F_*\cup E(\mathcal I)$. Skip conflicts. Write $P_0,F_0$ for restrictions to old pairs.

Replace the power of two in the scalar sum by

$$2^{d-|(P\cup F)\setminus E(V_0)|}\,\mu_n(P_0,F_0).$$

This gives the **output marked cap count**. Apply the backward difference $f(b_j)-f(b_j-1)$ in each specified cap to obtain exact grades at those prefixes. A prescribed arrow word fixes these grades given the initial grade. With no cut ($n=0$) and one final cap this reduces to the first formula. With exchangeable parent weights, terms may be grouped by permutations preserving marks and prefix sets; with named or nonuniform weights, their restricted parent measurements must also be respected.

**Why it composes.** Conditional on a parent, an admissible term contributes nothing unless all old pair demands match. When they match, each free new pair contributes two choices. Summing parent weights gives precisely $\mu_n(P_0,F_0)$. The output is a functional of new marks of the same type as the input, so it can be substituted at the next cut. Alternatively all cuts and their exact-grade differences can be evaluated in one finite sum. No intermediate graph is part of that expression. Empty marks give the graded population. Full marks can distinguish individual fillings: closure of this interface does not establish compression.

## Which marks are redundant?

Put $m(H)=\mu_n(H,\varnothing)$. Expanding each negative requirement gives $\mu_n(P,F)=\sum_{J\subseteq F}(-1)^{|J|}m(P\cup J)$. A positive mark containing a triangle vanishes. These identities hold for arbitrary parent weights and commute with every cut; no negative mark has to be stored as an independent coordinate. For all named queries the remaining positive marks on triangle-free edge sets are independent: their evaluations on triangle-free fillings form the square subset-incidence matrix, triangular with diagonal one. Further reduction must therefore restrict the measurements or the input populations.

On eight labels at grade four there are 176 parent shapes. For arbitrary weights on them, the linear measurements of total mass and all graded arrow words through depths 0, 1, 2 have cumulative rational ranks 1, 3, 7. In contrast, weighting the first arrows by (arrow, child stay count, child increase count) gives 648 populated bins and rank 176. Even without any named query, this richer histogram determines all 176 parent weights. The rank 7 does not establish an all-depth seven-coordinate rule. [Exact rank check](ramsey_mark_closure_rank.py).

[Calculator and tests](ramsey_closed_graded_layer.py): scalar layers through five labels; twelve marked/unmarked, nonuniform weighted path queries from three to five labels, each compared to both labeled enumeration and two consecutive applications of the formula.
