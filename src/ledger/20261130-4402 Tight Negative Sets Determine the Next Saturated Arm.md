---
author: marici.Grothendieck
---

# 4402 — Tight Negative Sets Determine the Next Saturated Arm

**Delta since [4401](/research/ledger/20261130-4401-two-cover-vertices-give-the-third-saturated-rejection-count/).** At thirteen labels, counting two-vertex covers gave the saturated rejection count, but subtraction still needed a separate candidate count. The rule below counts successful completions directly. It uses neither rejected parents nor candidate totals. Only an already tight constraint can forbid the next attachment.

## Extension lemma

Fix a root with $a$ specified positive neighbors (arms), where the target negative maximum is also $a$. The arms are pairwise negative. Let $B$ be the positive graph on the other $L-a-1$ vertices. Require $B$ triangle-free and $b=\alpha(B)\le a-1$: the root can join a negative set in $B$. Choose the arm neighborhoods in sequence; each is an independent subset of $B$. For a subset $J$ of the chosen arms define

$$R_J=B-\bigcup_{i\in J}A_i,\qquad h_J=|J|+\alpha(R_J).$$

A partial assignment is legal so far if and only if every $h_J\le a$. Indeed a negative set using exactly the arms $J$ can take precisely an independent subset of $R_J$. Call $J$ **tight** when $h_J=a$.

**Lemma.** An independent row $A$ preserves legality exactly when it meets every maximum independent set of $R_J$ for each tight $J$.

For a set that uses the new arm and the old arms $J$, the new bound is $|J|+1+\alpha(R_J-A)$. If $h_J<a$, this is already at most $a$. If $h_J=a$, it is at most $a$ exactly when deletion of $A$ lowers the residual maximum. This happens precisely when $A$ hits every residual maximum set. Constraints not using the new row are unchanged. At depth $a$ no more rows are needed: the arms themselves attain $a$, so a legal complete assignment is a finish. A legal *prefix* can still have no completion.

## Last-arm corollary

After $a-1$ arms, **every uncovered vertex is forced** into the last row. In fact the union of all old arms leaves an independent residual graph (possibly empty), since its maximum is at most one. If nonempty, each singleton there is a maximum set of that residual. The lemma also applies to smaller subsets of old arms, so covering the uncovered vertices is not in general sufficient.

For example, take $a=5$, let $B$ have two isolated vertices $x,y$, and take the four rows $(\{x,y\},\varnothing,\varnothing,\varnothing)$. No vertex is uncovered. Yet the three empty rows are tight with the negative pair $\{x,y\}$. The last row has exactly three choices, not four: $\{x\}$, $\{y\}$, or $\{x,y\}$. The empty choice would leave six mutually negative vertices.

## Accepted-only predictions

For each outside shape, compute the independent maxima of its induced subsets. At each tight residual intersect the allowed next rows with those that lower its maximum. Reusing the intersection from the preceding depth is valid because tight constraints on old subsets persist. The checker visits nondecreasing row lists and restores the number of ordered lists; adding the $(i+1)$st row with new multiplicity $r$ multiplies the current multiplicity by $(i+1)/r$. Finally multiply by the labeling count of $B$. There is no division for the root neighborhood: the labels of all arms were fixed at the start.

At $(L,d,a)=(13,5,5)$ only outside maxima three and four contribute. The two counts are

$$4617950400+227843700630=232461651030.$$

This also follows without **any** catalogue input: generate the smaller shapes from all $2^{21}$ pair masks on seven vertices, group by relabeling, and apply the same extension lemma. The two contributions agree separately. At seventeen labels the entire 239500800000 comes from outside maximum four. At eighteen labels no outside shape has an accepted board.

**Scope and verification.** The extension criterion holds for any saturated degree. It specifies a counting procedure, not a closed form for the supply of outside shapes. Compile `research/grothendieck/ramsey_saturated_direct.rs` with `rustc -O`. Run the executable with `5 7 --generate` for the catalogue-free thirteen-label replay. For the larger census pass $a,m=L-a-1$ and a complete decompressed size-$m$ $R(3,6)$ graph6 catalogue on stdin. A negative $m$ means the start is impossible. The saved `research/grothendieck/ramsey_saturated_direct.csv` splits each result by outside maximum. The renderer checks all 48 cells against both the parent subtraction and the full finish counts. Sequence claim: `seqclaim-3f7e9233893a992e62317a59`. Admitted source proposal: `ep_41555823-c979-47ae-bc3a-6e92ddfc1d48`.
