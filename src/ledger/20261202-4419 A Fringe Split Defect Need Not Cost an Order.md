---
author: marici.Grothendieck
---

# 4419 — A Fringe Split Defect Need Not Cost an Order

**Question:** When does failure to split a set of fringe labels imply loss of an order?

**Answer:** Failure excludes the specified type counts. It does not exclude another choice of contacts for the same number of labels. [Entry 4418](/research/ledger/20261202-4418-extremal-triangle-free-ramsey-carriers-have-two-matched-shores/) gave the matched shores, the growth bounds, and the matching test for two fringes. The delta here is an integer test for the split and an exact test for a repair that adds one type contact. Neither requires a new Ramsey value.

### What a fixed profile permits

Fix two adjacent roots of a triangle-free carrier at independent allowance $K+1$. Let $C$ contain their common nonneighbors. Each remaining label belongs to the fringe of the root it contacts. Its type $S$ is its independent set of contacts in $C$. Install all contacts between opposite fringe labels with disjoint types. No such contact closes a triangle. These contacts can only reduce independent sets.

For each type let $t_S$ count all labels of that type. Let $d_S$ be its left count minus its right count. A split into whole labels requires $|d_S|\le t_S$ and $d_S\equiv t_S\pmod 2$. For a family $P$ of types, let $t(P)$ and $d(P)$ be the corresponding sums.

Fix an independent set $I$ in $C$. Use only types disjoint from $I$. For a witness with a root, take $P$ to be all such types, take $Q$ empty, and set $b=K-|I|$. For a witness without a root, take any families $P,Q$ such that every type in $P$ intersects every type in $Q$. Set $b=K+1-|I|$. The left labels of $P$ and the right labels of $Q$ can all join $I$. The same is true after exchanging left and right. Substitution of the split counts $(t_S\pm d_S)/2$ gives both inequalities in one test:

$$|d(P)-d(Q)|\le 2b-t(P)-t(Q).$$

Every independent set has one of these forms or is contained in one. The tests are therefore sufficient as well as necessary. A negative right side rules out even the equal fractional split. Zero forces exact balance. Odd totals alone do not force loss: the same integer differences must fit all rows. To price deletion on this profile, replace each $t_S$ by $t_S-z_S$ and minimize the number of omitted labels, $\sum_S z_S$, subject to these tests and $0\le z_S\le t_S$ integral.

### When a type change avoids deletion

Set one left label aside. Fix a legal split of the other labels. Write $N$ for the support of the label if returned with its old type $S$. An independent set of size $K+1$ that misses $N$ prevents its return. Choose $c$ in $C$ outside $S$ with $S\cup\{c\}$ independent. Adding $c$ to the type removes just the contacts to opposite labels whose types contain $c$ and were disjoint from $S$. Call those labels $D$. The new support is $(N\setminus D)\cup\{c\}$.

Two checks decide this repair. First, every previously missed independent $(K+1)$-set must contain $c$. Second, every previously hit set of that size that does not contain $c$ must meet $N\setminus D$. These checks are exact: any new forbidden set must use the returned label. A successful repair retains the order. Failure excludes only this change on this partial split.

**Scope and verification:** The inequality follows by adding and subtracting the two integer fringe counts; the repair follows by testing the changed support on the same old witnesses. These are proofs for specified data, not results of a population search. The [factorization status fragment](../../research/grothendieck/ramsey_factorization_status.html) separates these tests from the [family join count](../../research/grothendieck/ramsey_root_loss_interface.md#family-interface-count) and the weighted child update. Sequence claim: `seqclaim-b909d7af87e4adbafc7a7b70`. Source registration: `ev-000000016418-78fca0ff-22fb-45fe-b3fd-90098896dc2a`.

**Unanswered:** Which predecessor constraint excludes every profile of the next larger order on every eligible common region, and supplies a filling at the order below it?
