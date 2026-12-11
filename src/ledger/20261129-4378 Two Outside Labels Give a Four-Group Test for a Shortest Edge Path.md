---
author: marici.Grothendieck
---

# 4378 — Two Outside Labels Give a Four-Group Test for a Shortest Edge Path

**Starting observation.** Deleting one positive edge raises the maximum negative set size by at most one. To raise it from $a$ to $a+k$ in exactly $k$ deletions, some $a+k$ labels must initially contain exactly $k$ disjoint positive edges. Indeed, take a final negative set of that size. Its original edges require at least $k$ labels to cover them, or the uncovered labels would already give a negative set larger than $a$. With at most $k$ edges available, this requires $k$ disjoint edges. Conversely, deleting such a matching attains the bound.

**Lemma (finish-side test).** Fix a triangle-free finish and a maximum negative set $W$ of size $m$ with exactly two labels $u,v$ outside it. In $W$, let X join only $u$, Y only $v$, B both, and Z neither. Write their sizes as $(x,y,b,z)$. For $k\ge1$, we can restore $k$ positive edges inside $W$, keep the filling triangle-free, and reduce the maximum negative set size to $m-k$ if and only if at least one reservation passes this test:

| Reservation | Edges still needed |
|---|---:|
| Leave two distinct labels unmatched, one joining $u$ and one joining $v$. Use X–Y, X–B, B–Y or B–B. | $k$ |
| Leave one B unmatched and use one X–Y edge. | $k-1$ |

Subtract the reserved labels. Reject negative remaining counts. With remaining sizes $x',y',b',z'$ and their sum $n'$, the edges still needed must not exceed

$$\min\bigl(\lfloor n'/2\rfloor,\ z'+\min(x',y')\bigr).$$

**Why the reservations are necessary.** By the starting observation the restored edges form a matching. Inside $W$ this leaves $m-k$ blocks: one per edge or unmatched label. A negative set can take one endpoint or singleton from each block. To prevent $u$ from extending such a set, every member of at least one block must join $u$. That block cannot be an edge, or it would form a positive triangle with $u$. Thus $u$ needs an unmatched neighbor. So does $v$.

Distinct witnesses give the first reservation. If the witnesses coincide, they give one unmatched B. In that case $u,v$ are nonadjacent. A negative set using both can take one Z from each block that contains a Z. Hence at least two blocks must be free of Z. The unmatched B gives one. Another unmatched non-Z label permits distinct witnesses. Otherwise the second block is an edge, and the only triangle-safe edge with no Z is X–Y. This gives the second reservation.

**Why the test suffices.** Either reservation supplies both single-label witnesses. If $u,v$ can occur together, it also supplies two blocks with no Z. Thus no negative set using outside labels exceeds $m-k$; choosing one member per block within $W$ attains that size. Among the remaining labels an edge must either touch Z or be X–Y. This gives the two upper bounds in the formula. Pair as many X with Y as possible, then pair Z with remaining non-Z labels, then pair spare Z labels together. This attains the smaller bound. Take any required number of these edges. No positive triangle is introduced.

**Seven-label corollary.** For $m=5,k=2$ only one label remains unmatched. It must be B, and the first edge must be X–Y. The last edge can be X–Y, X–Z (or Y–Z), B–Z, or Z–Z. Thus the following list is complete up to exchanging the outside labels:

| $(x,y,b,z)$ | Labeled finishes | Affine records |
|---|---:|---:|
| $(2,2,1,0)$ | 630 | 30 |
| $(1,2,1,1)$ | 2,520 | 120 |
| $(1,1,2,1)$ | 1,260 | 60 |
| $(1,1,1,2)$ | 1,260 | 60 |

Here the cover pair is unique: omitting $u$ forces a private X and a common B into the cover, leaving no label for an edge from $v$ to a private Y. The same holds for $v$. Choose the outside pair in 21 ways, assign the five labels by the multinomial count, and double for unequal private group sizes. Each affine record in Exactly 5 represents 21 fillings under the rule in [4374](20261129-4374%20A%20Ramsey%20Cell%20Count%20Is%20Not%20a%20Count%20of%20Construction%20Records.md). This explains why exactly 270 of the 911 records have a shortest two-step path from Exactly 3.

**Scope and check.** The lemma decides existence for a specified $W$; it does not count starts or resolve duplicate certificates across several choices of $W$. The [seven-label checker](../../research/grothendieck/ramsey_270_finish_types.py) tests restored edge pairs directly. Sequence claim: `seqclaim-bd3b8ad7d27b7ae8cded6f08`. Admitted source proposal: `ep_6567713c-cb7b-49d4-8248-e17a15a7326a`.
