# Bounded-grade trace inversion and one-hub restoration

**Question:** Which traces recover the supports on named hubs, and what do those supports force when one hub is restored?

Let a finite simple triangle-free graph have a known induced graph on a named hub set `C` of size `k`. Its remaining labels form an independent set `O`. For `o` in `O`, its support `S(o)` is its set of hub neighbors. Its omission mask is `M(o) = C − S(o)`. Multiplicities count labels, not just distinct masks. Define `z(T)` as the number of labels whose masks contain `T`; in particular, `z(∅) = |O|`.

### Lemma 1 — Edge repair

For an internal hub edge `uv` and `R` disjoint from `{u,v}`,

```text
z(R ∪ {u,v}) = z(R ∪ {u}) + z(R ∪ {v}) − z(R).
```

**Proof.** Every outside label misses `u` or `v`, since it cannot complete a triangle. Restrict to labels missing all of `R`. Within this set, the labels missing `u` and those missing `v` have union of size `z(R)`. Inclusion–exclusion gives the identity. A zero trace for selecting both endpoints does not imply a zero omission count.

### Theorem 2 — Bounded-grade trace inversion

Suppose every outside support has size at least `r`, with `0 ≤ r ≤ k`. For each independent `R ⊆ C` of size at most `k−r`, retain only the hubs in `R` and all of `O`. Let `F(R)` be the independent-set count of that induced graph, including the empty set. Equivalently, it is the trace of the independent-subset projector on its named-label blades. The values `F(R)`, including `F(∅)`, determine the multiplicity of every outside support.

**Proof.** First recover the contribution with hub part exactly `R`. For independent `R`, every subset `T` of `R` is independent, and its compatible outside labels form a free set of size `z(T)`. Therefore

```text
F(R) = Σ_{T ⊆ R} 2^z(T).
```

In increasing order of size, subtract the terms for proper subsets to read `2^z(R)` and hence `z(R)`. Next extend `z` to all hub sets through size `k−r`: for any nonindependent set choose an edge in it and apply Lemma 1. Each term on the right has smaller size. Finally, no omission mask can have more than `k−r` labels. In decreasing order of size compute

```text
m(M) = z(M) − Σ_{L ⊋ M, |L| ≤ k−r} m(L).
```

This is the multiplicity of the support `C − M`, since `z(M)` counts precisely the masks containing `M`. With the hub graph fixed, these multiplicities determine the graph up to permutation of outside labels. They do not identify a separately named outside label without its mark. The theorem gives a sufficient grade bound, not a minimality claim.

**Corollaries.** Five hubs and minimum support size three require at most grade two. Six hubs and minimum support size two require at most grade four, even if the hub graph contains edges or the parent has repeated supports. For the five-hub application with a fixed four-label path decoration, first divide the exact-hub contribution by its known compatible decoration count (positive because the empty choice is allowed). The bare trace formula above does not assume such a decoration. See the [adjacent one-contact deletion lemma](ramsey_adjacent_one_contact_deletion_blades.md).

### Lemma 3 — One-hub restoration

Keep the existing labels and contacts. Restore one hub `c`. Suppose every parent outside support has size at least two. Require the child outside supports to be distinct and of size at least three. A parent support `S` can produce only `S` and `S ∪ {c}`; child types from different parent types cannot coincide, since deleting `c` recovers the parent type.

| Multiplicity | Size of `S` | Contacts to `c` among these copies |
|---:|---:|---|
| 1 | 2 | Exactly one |
| 1 | At least 3 | Zero or one |
| 2 | 2 | Impossible |
| 2 | At least 3 | Exactly one |
| At least 3 | Any | Impossible |

Thus, unless an impossible type occurs, the minimum outside-contact cost of these two requirements is exactly `f+d`, where `f` counts singleton types of size two and `d` counts doubled types of size at least three. The table proves necessity. To attain this cost for the stated requirements, contact every forced singleton, choose one copy of each doubled type, and make no optional contact. In the order-19 low-contact branch, `f+d > 2` excludes restoration. A smaller cost does not by itself settle triangle exclusion, degrees of the hubs, the independence bound, or any named deletion obligation.

The [two-coordinate selection lemma](ramsey_low_contact_pair_selection.md) gives the exact parent test for a specified target pair and marked deletion.

**Unanswered:** Which surviving restorations realize a new deletion-count pair? Neither the inverse nor the cost bound uses the fixed numerical baseline or asserts coverage of it.
