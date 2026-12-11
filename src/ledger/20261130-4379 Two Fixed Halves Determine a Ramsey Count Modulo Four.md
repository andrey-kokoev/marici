---
author: marici.Grothendieck
---

# 4379 — Two Fixed Halves Determine a Ramsey Count Modulo Four

**Lemma.** Let $E(n,a)$ count labeled triangle-free positive graphs with largest negative set of size exactly $a$. Fix a binary split of $q=2^d$ named labels among the $n$ labels, where $d\ge 2$ and $a<q$. Put $h=q/2$. Let $K$ count the fillings in this cell in which the block is complete bipartite on its two fixed halves and each outside label treats each half uniformly. If $d$ is odd, then $E(n,a)\equiv K\pmod4$. No choice of block or halves is counted.

**Proof.** Let $G$ act by all binary-tree swaps, fixing the outside labels. Its order is a power of two. An orbit of size two has an index-two stabilizer, which is normal and fixes both points. Larger orbits have no point fixed by any index-two subgroup. If $s$ is the number of such subgroups and $F(H)$ counts fillings fixed by $H$, then

$$ E(n,a)\equiv\sum_{[G:H]=2}F(H)-(s-1)F(G)\pmod4. $$

Each index-two subgroup is the kernel of a nonzero sum of swap parities by level. Indeed, swaps generate the group, and swaps at a given level are conjugate. Parity at each level gives an independent homomorphism (composition permutes the nodes before adding their swap bits). Hence $s=2^d-1$.

Under $G$ there is one unordered pair orbit per level, classified by the first split separating the two labels. At most one level can be positive: a lower positive pair and a label across a higher positive split would form a triangle. At least one is positive since $a<q$. Each choice gives a disjoint union of balanced complete bipartite graphs, with negative maximum $h$. Each outside label must miss the entire block: it treats the block uniformly and cannot join a positive edge at both ends. Thus $F(G)=dE(n-q,a-h)$, with impossible sizes counted as zero and $E(0,0)=1$.

**Which kernels change this count?** A $G$-orbit splits under a parity kernel exactly when the stabilizer of a representative contains no swap product of odd selected parity. A selected level below the top two has at least four nodes. A swap there disjoint from the two labels fixes the pair and has odd parity. Such a kernel therefore changes neither pair nor vertex orbits. For kernels involving only the top two levels, the possibilities are:

- Top parity alone keeps the halves separate. Set this kernel aside.
- Second-level parity alone leaves vertex orbits unchanged. A pair inside a half is fixed by swapping quarters in the other half. Cross-half pairs, however, split into two classes: aligned and crossed quarter pairs. A swap preserving a cross-half pair cannot interchange quarters in just one half.
- The sum of the two parities leaves both vertex and pair orbits unchanged. For an inside pair use the other half's quarter swap. For a cross pair take a representative at the same position in each half; the top swap fixes the unordered pair.

Only the second-level kernel gives extra patterns among the transitive kernels. Choose just one of its two cross classes (two choices). Edges within each quarter are forbidden because its labels share a positive neighbor across the halves. The second-level edges can all be on or all off (two choices). The quarter graph is a four-cycle or two disjoint edges, expanded into equal negative groups. Both have negative maximum $h$. The four extra patterns therefore contribute $4E(n-q,a-h)$. All transitive kernels together cancel the full-group correction modulo four.

**Count for the remaining kernel.** The actions inside the halves are independent. A half containing edges has $d-1$ patterns, each with negative maximum $h/2$. All pairs from it to the other half and to outside labels must be negative. If both halves contain edges the contribution is $(d-1)^2E(n-q,a-h)$. If only one contains edges the contribution is $2(d-1)U$, where $U$ counts completions for one fixed choice of the nonempty half and one fixed level in it. This count does not depend on that level: the half contributes a fixed $h/2$ to the negative maximum and has no external positive pair. The empty half still permits uniform attachments. If neither half contains edges, cross-pairs must all be positive to prevent a negative $q$-set. The contribution is then $K$.

For odd $d$ both extra coefficients vanish modulo four. **For even $d$ the correction is explicit:**

$$E(n,a)\equiv K+E(n-q,a-h)+2U\pmod4.$$

**Row consequence.** In the odd-depth case let $s'=a-h\ge1$. In a filling counted by $K$, partition the outside labels into $L,R,Z$ according as they join only the left half, only the right half, or neither. None can join both. The triangle-free set $L\cup Z$ misses the right half, so its negative maximum is at most $s'$. Also $R$ is negative and misses the left half, so $|R|\le s'$. Thus $K=0$ if $n-q>R(3,s'+1)-1+s'$. For $q=8,a=6$, at most seven outside labels are possible. The Exactly 6 count is divisible by four from row 16 onward. This is not a zero-cell claim.

**Verification and scope.** The [eight-label kernel checker](../../research/grothendieck/ramsey_eight_block_mod4.py) enumerates the eight-label level-parity cases. It finds three full-group patterns and seven for the exceptional transitive kernel, as predicted. The general depth result uses the orbit proof above, not extrapolation from that check. Sequence claim: `seqclaim-4979caf68e80cc4461306b77`. Admitted source proposal: `ep_5ebafa8f-1979-442d-96ce-c1ca50222446`.
