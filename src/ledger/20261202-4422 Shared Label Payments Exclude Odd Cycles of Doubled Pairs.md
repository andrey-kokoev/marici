---
author: marici.Grothendieck
---

# 4422 — Shared Label Payments Exclude Odd Cycles of Doubled Pairs

**Question:** What restriction on the order-55 candidate is stronger than the triangle test in [entry 4421](/research/ledger/20261202-4421-shared-neighbors-can-block-three-doubled-indices/)?

**Answer:** In the exact indexed, cost-eight construction, the ordinary shared labels give a two-color test. Apply it to the exceptional classes $C,D$, which have the same index matching to shores $A,B$. Name the matched shore endpoints $a_i,b_i$ in this argument (rename the $B$ indices if necessary). Record a pair $ij$ when neither $c_i d_j$ nor $c_j d_i$ is a contact. The recorded graph must be bipartite. Entry 4421 excluded triangles supplied by common neighbors. The new test also excludes a five-cycle, even if each missing contact has a different cause.

### The two colors are actual contacts

For each $i$, at least one of $aC\sim b_i$ and $bC\sim a_i$ is necessary. Otherwise $a_i,b_i$, the five private $C$-labels other than $c_i$, and the two shared labels $aC,bC$ give nine independent old labels. The three arms outside $A,B,C$ can join them, above the successor allowance eleven. This uses the exact indexed links into $C$ and the noncontact $a_i b_i$. Color $i$ red for the first payment and blue for the second. If both are present, choose either.

Suppose a recorded pair $ij$ is red at both ends. Double $i,j$ by taking $c_i,d_i,c_j,d_j$. Add the four unused $A$-labels. The shared label $aC$ misses all selected $A,C$ labels by ownership. It misses $d_i,d_j$ because it shares neighbors $b_i,b_j$ with them, respectively. Thus $aC$ is a ninth independent label, and the three outside arms again give twelve. Two blue ends fail by the same argument on shore $B$, using $bC$. Every recorded edge therefore needs opposite colors. The proof also applies to $E,F$ after naming their common shore matching.

### What to test next

Apply the test first to pairs where both directions are impossible by triangle exclusion. No choice of exceptional contacts can remove those recorded edges. An odd cycle rejects that private pattern. A connected bipartite component allows only two payment choices, related by swapping the colors. Repeat with the payments for $D$, and on the other exceptional interface with the payments for $E,F$. These choices use the same endpoint degree budgets. For example, in the sharp model with a private matching inside the large $A,B$ block and one designated shared contact at each large endpoint, each large endpoint has exactly two places for the ordinary payments. Separate two-colorings need not meet that joint count.

**Scope and verification:** The two independent-set witnesses above are the symbolic proof. The result requires exact indexed links and a common matching for each exceptional pair of outside classes. It does not require copied opposite interfaces or a straight/crossed bundle table. No search was used. Sequence claim: `seqclaim-e4229fcbfc5854b19db24a4e`. Source registration: `ev-000000016421-15f118af-103a-426a-9b6d-12769d05dd7d`.

**Unanswered:** Can the four opposite interfaces force their designated shared-label hits while the two recorded graphs admit payment choices that fit the same endpoint budgets? Failure for every such assignment would exclude the sharp indexed route, not every six-arm filling. Success would still require a full independence check before claiming order 55.
