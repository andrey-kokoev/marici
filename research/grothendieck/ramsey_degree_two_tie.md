# The degree-two tie reduces to pair incidences on one fewer label

This calculates the tie part of the [pooled two-edge count](ramsey_pooled_edge_transfer.md) when both insertion degrees are two and the second cover shift is two. The smaller-graph calculation uses no maximum-set families, constructed extensions, or eight-cover coefficients.

## Fix the first neighbors before counting the second attachments

Let the intermediate graph have $m$ vertices, cover size $c$, and a specified degree-two vertex $v$. Write $B=H-v$, $D=N(v)$, and $a=m-c$. In the tie branch, $\alpha(B)=a$ and $\alpha(B-D)=a-1$. Conversely, a labeled triangle-free $B$ with this independence number and any nonedge $D=\{p,q\}$ satisfying the second condition give exactly one tied extension. Let $h(S)=a-\alpha(B-S)$ and $E=\{D:D\text{ is a nonedge},\ h(D)=1\}$. All pair sets below are subsets of $E$.

The second attachments are an ordered singleton $\{x\}$ and an independent set disjoint from it, both blockers (they must meet every maximum independent set of $H$). The singleton cannot be $v$: in a tie there is a maximum set avoiding $v$. For an independent set $S$ in $B$ with $h(S)>0$, define

$$P(S)=\{D\in E:h(S\cup D)\ge2\},\qquad Q(S)=\{D\in E:S\cap D=\varnothing\}.$$

Here $P(S)$ tests the maximum sets **using** $v$: after deleting $D$ and $S$, fewer than $a-1$ old vertices can be taken. The condition $h(S)>0$ already tests the maximum sets **avoiding** $v$.

For each singleton $x$ and independent $Y\subset V(B)-\{x\}$ with $h(x),h(Y)>0$, put $P_x=P(\{x\})$. Sum the following three terms:

| Second arm | Contribution summed over $D$ |
|---|---:|
| $Y\cup\{v\}$ | $|P_x\cap Q(Y)|$ |
| $Y$ with $h(Y)\ge2$ | $|P_x|$ |
| $Y$ with $h(Y)=1$ | $|P_x\cap P(Y)|$ |

**Proof.** The singleton passes both blocker tests precisely for $D\in P_x$. If the second arm takes $v$, it automatically hits the maxima using $v$; it is independent exactly when $D$ avoids $Y$. Otherwise it must also pass the test on $B-D$. If $h(Y)\ge2$ that test is automatic, since deleting more vertices cannot increase independence number. This accounts for every disjoint blocker pair once.

Let $W(B)$ denote the resulting sum. In the normalization of the pooled count the tie term is

$$\frac{2}{m-1}\sum_{B\ {\rm labeled},\ |B|=m-1,\ \alpha(B)=m-c} W(B).$$

The factor fixes the other endpoint of the first distinguished edge: two of the $m-1$ possible labels are neighbors of $v$. This expression has a fixed number of cases for all $m$. Its data size is **not constant**. Each incidence mask has at most $\binom{m-1}{2}$ positions. The test uses only losses capped at two; these can be computed by the induced-subgraph rank recurrence $r(U)=\max(r(U-w),1+r(U-N[w]))$. No maximum sets need to be constructed.

## Does the remaining correlation disappear in the labeled sum?

For $m=10,c=5$, the three contributions are respectively **8,454,436,704**, **4,894,439,424**, and **11,367,661,088**. Their sum, **24,716,537,216**, agrees with an independent count that starts from the 10-vertex intermediate graphs and inspects their actual maxima. The only-in and only-out branches contribute 36,404,190,144 and 8,701,278,480. All three branches sum to the earlier pooled count 69,822,005,840.

In the weak third term, keep the exact number of eligible pairs for each arm, but replace their intersection by $|P_x|\,|P(Y)|/|E|$ (skip empty $E$). Even after summing over **all labeled smaller graphs** in this row, exact minus factorized is $-11792422415654/415701$, not zero. This rejects that specific cancellation, not every possible aggregate identity.

There is also a per-source obstruction. The two edge lists below have the same degree sequence, independence number five, 18 eligible pairs each, and identical four ordinary attachment-pair polynomials. Their tie contributions $W(B)$ are **919 and 969**.

```
ae be bi cg ci df dh eh fg fi gh hi
ah bd bi cf ch de eg ei fg fi gh hi
```

**Conclusion.** This is a computable smaller-graph correction, not a recurrence on four scalar totals. The identity separates the independent-placement condition, the automatic case, and the simultaneous rank test. Whether their labeled sums have a smaller fixed-size representation remains open.

[Checker](ramsey_degree_two_tie.py): the default run checks the witness and all intermediate cover classes at orders four through seven. Use `--catalogues r36_9.g6 r36_10.g6` for the numerical row above. Only shapes of independence number five at each order are used, with their exact labeling multiplicities.
