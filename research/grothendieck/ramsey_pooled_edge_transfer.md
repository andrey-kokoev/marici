# What survives after pooling two edge extensions?

Start from the [edge transfer](ramsey_edge_cover_transfer.md). Use two new, labeled endpoints at each step. Fix the endpoint labels and sum over the other neighbors. In particular the first root has degree $d$ **in the intermediate graph**, not necessarily in the final graph. Fix the intermediate order $m$ and minimum cover size $c$. Sum over both possible first source cover sizes, $c-1$ and $c-2$. Conditioning on one of these alone does not give the cancellation below.

## Exactly one degree mark survives

Let $F(H;t)$ be any second-attachment polynomial invariant under relabeling the intermediate graph $H$. For example, let $F=K(J;t)$ count ordered disjoint pairs of blockers; $[t^e]F$ selects the second cover shift two and second root degree $e+1$. Write $T_d(F)$ for the pooled two-step sum and $n_d(H)$ for the number of vertices of degree $d$. All sums on $H$ below are over **labeled** triangle-free graphs on $m$ vertices of cover size $c$. For $d>0$,

$$T_d(F)=\frac{d}{m(m-1)}\sum_H n_d(H) F(H;t).$$

**Proof.** Read the first step backwards. There are $d n_d(H)$ choices of an oriented edge with tail of degree $d$. Deleting its endpoints removes one unit of cover exactly when the endpoints meet every maximum independent set of $H$. Otherwise it removes two units. These are complementary predicates on the same oriented edge, and the second-step weight $F(H;t)$ is identical for both predicates. Adding both first shifts removes the predicate completely. Divide by $m(m-1)$ to fix the first two endpoint labels. This is an identity for the intermediate-cover pool, not a statement that two particular sources cancel each other.

**What does not cancel.** Take the degrees and intermediate cover of the [two-step collision](ramsey_edge_cover_transfer.md#two-steps-an-exact-update-and-a-collision): $m=10,c=5,d=2,e=1$. The first-shift-one contribution to $[t]T_2(K(J))$ is 57,707,910,112. The first-shift-two contribution is 12,114,095,728. The pooled count is **69,822,005,840**. Replacing the joint mean of $n_2$ and $[t]K(J)$ by the product of their separate means gives approximately **71,404,608,962**. Thus fixed-degree correlation survives even after summing all labeled sources in both cover classes. The test does not rule out deriving that joint mean from some other statistic.

## An exact projection without any degree mark

Now sum over the first degree with weight $1/d$. This counts each nonisolated first root once, regardless of its degree. The only missing roots are isolated. They have an explicit rule on four ordinary pair polynomials.

Write $I$ for all independent attachments and $J$ for blockers. For $i,j\in\{I,J\}$ put $K_{ij}(B;t)=\sum_{X\in i,Y\in j,X\cap Y=\emptyset}t^{|X|}$, and let $S_{ij}(m,c)$ be its labeled sum. If $H=B+w$ with $w$ isolated, then

$$K_{ij}(H)=K_{ij}(B)+tK_{Ij}(B)+K_{iI}(B).$$

Indeed each maximum independent set of $H$ contains $w$. An attachment containing $w$ blocks automatically; an attachment avoiding $w$ is a blocker exactly when it was one in $B$. The three terms put $w$ in neither arm, the first arm, or the second arm. This also handles the cases where one or both blocker tests are absent.

Combining the two identities gives

$$(m-1)\sum_{d=1}^{m-1}\frac{T_d(K_{ij})}{d}
=S_{ij}(m,c)-\left(S_{ij}(m-1,c)+tS_{Ij}(m-1,c)+S_{iI}(m-1,c)\right).$$

To see the factor, the degree sum on each $H$ gives $m-n_0(H)$ and a distinguished isolated vertex has $m$ choices of label. Removing it preserves the cover size. **No joint degree-and-blocker statistic remains in this projection.** It is one linear combination of the first-degree counts, not an inversion for a specified first degree and not a closed recurrence for all $C_k$. The second degree is still available by extracting any coefficient of $t$.

## Checks

Run `python research/grothendieck/ramsey_pooled_edge_transfer.py`. For intermediate orders 4–7 it checks both first shifts against direct forward extension for each nonempty positive cover class at degree pairs $(1,1),(2,2),(3,3)$. It also checks the projection for all four attachment polynomials and all their coefficients. To reproduce the 10-vertex row, pass `--collision-row path/to/r36_10.g6`; only the intermediate shapes of independence number five are used, weighted by their exact number of labelings. No $C_8$ power coefficients are inputs or outputs.
