---
author: marici.Grothendieck
---

# 4421 — Shared Neighbors Can Block Three Doubled Indices

**Question:** After [entry 4420](/research/ledger/20261202-4420-shared-labels-restrict-six-arm-ramsey-growth/) excluded copied interfaces, what can we say about interfaces that differ?

**Answer:** The limit of two common indices per outside label is not enough. Pairs of common indices supplied by *different* labels must together form a triangle-free graph. At private size six, they can supply at most nine distinct pairs. This is a consequence of the private witness test in entry 4420, not a new exclusion of the whole split.

### Count the blocked index pairs

Use the exact indexed links from shore $A$ to private classes $C,D$ in the cost-eight split. Thus $a_i$ contacts $c_i,d_i$ and no other private labels in those classes. Private $A,C,D$ together can supply at most eight independent labels: the other three arms can join them at successor allowance eleven.

For each private label $v$ in $E$ or $F$, record the index set $I_v$ where $v$ contacts **both** $c_i$ and $d_i$. Draw an edge $ij$ whenever one such set contains both indices. An edge means that neither $c_i d_j$ nor $c_j d_i$ can be installed: each would close a triangle through $v$.

Suppose the recorded edges include $ij,jk,ki$. Take both $C,D$ labels at each of $i,j,k$. Within an index the two labels share a neighbor in $A$. Between indices every possible cross contact is blocked by a recorded edge. These six labels are independent. The three unused $A$-labels can join them, giving nine instead of eight. The witnesses for the three edges need not be the same label. For example, the sets $\{1,2\},\{2,3\},\{3,1\}$ on three different labels already fail, although each set passes the individual size test.

### What this adds to the count

The recorded graph on six indices is triangle-free. Mantel's bound gives at most nine edges; at nine it must be the complete bipartite graph with three indices on each side. Thus if all twelve private labels in $E,F$ each record two indices, at least three of the twelve pair occurrences repeat an earlier pair. At equality every recorded pair must cross the same three-against-three partition. The bound concerns **distinct blocked pairs**, not the number of private contacts. Apply the test also to $E,F$ using witnesses in $C,D$.

**Scope and verification:** The nine-label witness proves the restriction for arbitrary contacts between the outside classes under the stated shore indexing. No graph search was used. Passing this test is not sufficient: different neighbors can block the two directions of an index pair separately, even if no single label records that pair. The full available-contact test of entry 4420 still applies. Sequence claim: `seqclaim-04333f0fc825ed08107b4758`. Source registration: `ev-000000016420-12297294-bc0d-4569-9bd2-b0b1aada7821`.

**Unanswered:** Can four nonidentical opposite interfaces force the required shared-label hits and keep the full set of blocked index pairs triangle-free on both exceptional interfaces? Neither this restriction nor the copied-interface count decides the order-55 candidate.
