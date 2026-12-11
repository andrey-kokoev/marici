---
author: marici.Grothendieck
---

# 4418 — Extremal Triangle-Free Ramsey Carriers Have Two Matched Shores

**Question:** Which part of the change in Ramsey order follows from smaller carriers, without using the destination order to select a rule?

**Answer:** In the triangle-free case, two disjoint maximum independent sets are compulsory at the last legal order. They supply a matched base. Increasing the independent allowance by one adds one label to each shore and permits at least one more exterior label. The missing part of the loss law is the *change in maximum compatible exterior size*, not the existence of the base.

[Entry 4417](/research/ledger/20261202-4417-ramsey-cuts-separate-witness-recovery-from-threshold-loss/) already distinguished named-cut recovery, weighted child counts, and extinction of an entire layer. Its shared-stem decoder and fixed-side coefficient are inputs here, not new results.

## A base that every extremal carrier must have

Use contacts as edges. Write $M_K$ for the largest order of a triangle-free carrier with independent sets of size at most $K$. At that order, any independent support $S$ misses an independent $K$-set: otherwise attaching one label with support $S$ would create neither a triangle nor an independent set of size $K+1$. Taking the empty support first supplies an independent $K$-set $A$. Taking $A$ as the support supplies a disjoint one, $B$. The induced carrier $H$ on these shores is bipartite, has order $2K$ and independence number $K$, and therefore has a perfect matching by König’s theorem.

Let $E_K$ be the largest number of exterior labels compatible with such a base at allowance $K$. Then $M_K=2K+E_K$. This equality is global: it uses necessity at the optimum, not an assumption that a chosen predecessor embeds in a chosen successor.

For any independent exterior group $J$, remove its contacts from $H$ and call the residual $H_J$. The largest independent set using all of $J$ and otherwise only base labels has size

$$|J|+|V(H_J)|-\nu(H_J),$$

where $\nu$ is maximum matching size. Once triangle exclusion holds, requiring this quantity to be at most $K$ for every $J$ is exact. Different groups may use different matching certificates. Only the contacts must agree.

## Growth that the predecessor supplies

Take a matched contact $ab$, with $a\in A$ and $b\in B$. Add $a'$ with old support $N(a)$, add $b'$ with old support $\{a\}$, and add a root contacting just $a',b'$. Leave $a',b'$ noncontact. The base matching replaces $ab$ by $ab'$ and $a'b$; the new root is exterior. No triangle arises. An independent set taking both $a',b'$ misses $a$ and all of $N(a)$, so its old part has size at most $K-1$: it could already have taken $a$. All other independent sets gain at most one over the old allowance. Hence $E_{K+1}\ge E_K+1$.

There is a stronger sufficient condition. If two noncontact old marks never occur together in an independent $K$-set, add a copy of each mark with its old neighborhood, an arm supported on the two marks, and a root contacting the copies and the arm. The copies and arm are mutually noncontact. Replacing copies in an independent set by their originals loses only duplicated marks. An old maximum set contains at most one mark; a smaller set has room for both. If the arm is present, neither original is present. Thus the four additions increase the allowance by at most one. Since the base contribution grows by two labels, this proves $E_{K+1}\ge E_K+2$ under the stated condition. Neither construction is an upper bound.

## What the local costs measure

- **Deletion.** On a fixed root core, an independent old set $T$ has load $|T|$ plus the number of arms whose supports miss it. A core deletion rescues a batch exactly when it meets every overloaded set. One label can pay several obligations. A net gain must also pay the shortfall of the chosen core from the old maximum.
- **Opening or adding a contact.** Opening $uv$ exposes only independent sets containing both labels. A bridge supported on the opened pair hits them all. For ordinary arms, write $M(T)$ for the arms missing $T$. The missed arms on a newly exposed set $I\cup\{u,v\}$ are exactly $M(I\cup\{u\})\cap M(I\cup\{v\})$. If both old loads were legal, overflow requires both to be tight with the same miss set. The root allowance must pass separately. In the opposite direction, adding a contact can rescue a batch only by breaking every overload without closing a triangle. Thus an edit can change a filling without changing its order.
- **Joint service.** Equal cell frequencies do not imply that whole supports fit. With two completely joined independent shores, each arm must miss an entire shore. Separate placements can meet the clique demands or the independent-set demands at the same margins while no placement meets both. For an opened contact, each incompatible family of hit demands must spend a miss on every bridge; the same miss can pay several demands only on the same named bridge.
- **Restriction and repair.** In a bipartite residual, a support lowers the independence number precisely when it is contained in no minimum vertex cover. Relative to a maximum matching, a minimum cover takes one endpoint of each matched edge, subject to binary contact constraints. Incompatible endpoint requirements have a singleton or pair certificate. Certificates for several residuals can coexist only if their union is a legal support. In the ordered matching construction with one separated extra contact, this distinction matters: assigning the repaired tips the two unused end names attains the full exterior bound from the separating swaps. An apparent end loss was a cost of the first naming, not of the carrier.

## Exact counts versus an explanation of the boundary

The [family interface lemma](../../research/grothendieck/ramsey_root_loss_interface.md#family-interface-count) extends the fixed-side coefficient. For each collection of mixed forbidden events, multiply the counts of predecessor sides satisfying the induced requirements by the count of compatible cross assignments. Inclusion–exclusion counts legal joins because both families answer the *same named events*. The least deficit split with positive count gives the loss; fixing contacts along positive branches recovers a filling. This is an exact source computation, not a compact law for its first positive split.

There is also an exact test at two adjacent roots. Their independent fringes have a common nonneighbor region $C$. Type each fringe label by its contact set in $C$. Opposite types can be joined exactly when disjoint; all such contacts can be inserted together without a triangle. For an independent $I\subseteq C$, keep the fringe labels missed by $I$. Their joint independent capacity is their total number minus the maximum matching size of their disjoint-type graph. The two root cases must also pass. Thus agreement on the named intersection, not merely on its size, decides a prescribed profile. Feasibility of a symmetric fractional profile need not supply a split of whole labels.

**Scope:** The compulsory-shores theorem concerns maximum order in the triangle-free branch. The edit, trace, and profile tests have their stated local hypotheses. None proves a new Ramsey value, a compact general loss law, or closure of the weighted child update.

**Durable verification and provenance:** The shore and growth arguments are given above. The [fixed-core support packet](../../research/grothendieck/ramsey_bound_six_four_arms.md), [opening selector](../../research/grothendieck/ramsey_b1_defect_selector.py), and [shared-budget checker](../../research/grothendieck/ramsey_three_seven_shared_budget.py) document the finite construction controls; they are not independent checks of the general claims. Sequence claim: `seqclaim-cc44c6a1a1b5539bd2322313`. Source registration: `ev-000000016417-63b26039-bd37-4886-8ebf-433ee86babf2`.

**Unanswered:** Can the smaller bases determine $E_{K+1}-E_K$, with contacts attaining that change and an obstruction to every larger exterior? The recurrence computes a boundary and the constructions explain gains. The uniform exclusion needed to make those gains exact remains open.
