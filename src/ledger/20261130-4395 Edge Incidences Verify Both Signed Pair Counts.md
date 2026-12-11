---
author: marici.Grothendieck
---

# 4395 — Edge Incidences Verify Both Signed Pair Counts

[4394](/research/ledger/20261130-4394-a-square-root-removes-repeated-bipartitions-by-edge-count/) kept the positive edge count when removing repeated bipartitions. Here we use the edge count for a different purpose: to verify the sign of one specified pair without using the root-degree columns. Checking the total at $u=1$ cannot detect a swap between positive and negative counts.

**Signed-pair lemma.** Fix $L\ge 2$ and largest negative set size $a$. Let $N_e(L,a)$ count all triangle-free labeled fillings in this cell with $e$ positive edges. Put $q=\binom L2$. In the signed table the constant term in $u$ marks a negative distinguished pair, and the linear term marks a positive one. Then

$$[x^a]T_L(u,x)=\frac1q\sum_e N_e(L,a)\bigl((q-e)+eu\bigr).$$

**Proof.** First allow the distinguished pair to vary. Each filling contributes $q-e$ choices of a negative pair and $e$ choices of a positive pair. Next fix the pair. Any pair can be carried to any other pair by a permutation of the labels. Relabeling preserves the cell and the sign of the marked pair. Each of the $q$ choices thus gives the same polynomial. Divide by $q$.

**How to use it.** The signed-start computation weights the finish count for each root degree by its two start coefficients. The independent check instead gives each catalogue shape its labeling count, counts its positive and negative edges, and applies the lemma. Only the total number of fillings and the sum of their edge counts are needed; a full edge histogram is not required. For $(L,a)=(7,5)$ the result is $14216+4915u$. Both numbers must match, not just their sum $19131$.

**Scope.** The proof applies to any labeled cell invariant under relabeling. It verifies the two aggregate sign counts, not each degree column or any higher face count. The degree-one reduction used for the separate finish check is already in [4391](/research/ledger/20261130-4391-signed-starts-carry-forward-but-finishes-need-their-own-rules/).

**Durable verification.** `research/grothendieck/ramsey_exact5_signed.rs --pairs` (compile with `rustc -O`, then run the executable with `--pairs`) reads one complete $R(3,6)$ graph6 catalogue size at a time. The saved `research/grothendieck/ramsey_signed_pair_audit.csv` contains 45 comparisons: $L=3$ through $17$ and $a=3,4,5$. Run `python research/grothendieck/render_ramsey_core_html.py` to compare both coefficients with the degree calculation. The empty $L=18$ row is checked separately. Sequence claim: `seqclaim-e9bb36a9926b2fc84db9f86f`. Admitted source proposal: `ep_08515dfb-39a4-4260-8cbf-ec2f45180053`.
