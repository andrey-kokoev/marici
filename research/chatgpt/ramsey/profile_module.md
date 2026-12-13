# When contacts between parts expose a marked pair

**Question:** Can we keep hidden contacts inside copies if we use different
colors between different pairs of copies?

**Answer:** No, if all contacts between any two copies have one color.
In fact, let A contain the marked pair. Suppose each outside site has one
color to all of A. The color can depend on the outside site. If the pair
stays hidden and the outside is nonempty, A must have at least three more
sites than the outside. A more general test below permits mixed contacts
from some outside sites to A.

## Rule and observations

Fix the rule, ordered sites, labels and marks. Compare two legal parents
that differ only on p = uv. Permit undirected single-pair toggles and tests
of fully specified addition plans. A toggle reports success or refusal.
Do not inspect original colors or remove original sites. This is the model
of [profile_toggle.md](profile_toggle.md). The result also applies if actual
additions are allowed. The proof uses neither a catalogue nor a search.

Choose one color c. Let b be its prohibited order. Write H for the parent
with p of color c and G for the other parent. A c-step toggles a pair other
than p from the opposite color to c. The two hypotheses specify that common
color before the step. The observer requests only an undirected toggle.
A c-step cannot create a violation of the opposite color.

## A sufficient test for exposure

Take any set A containing u and v. In H let a be the largest order of a
c clique in A. Choose a c clique P in A that contains u and v. Write s for
its order. In particular, P can be just the marked pair. Suppose the sites
outside A split into two sets C and D as follows:

- Each site of C has color c to every site of P. Its contacts to A minus P
  can have either color.
- No site of D has color c to any site of A.

Contacts within the outside set are unrestricted except for legality. Put
t = |C| + |D|. Then

    |D| >= a - s + 1  implies that an experiment distinguishes G and H.

If t >= b-s, only toggles are needed. Otherwise the experiment also uses a
plan test. The test is sufficient. Its failure does not prove concealment.

### 1. Prepare the outside sites

Set k = b-s, which is positive. Write w(X) for the largest order of a c
clique in X, with w(empty) = 0. Initially w(C) <= k-1 because C has color c
to P in H. Keep all contacts meeting A unchanged during this stage.

Increase w(C union D) to at least k, or make the whole outside a c clique
if t < k. If the outside already has a clique of order k, do nothing.
Otherwise use these c-steps, stopping as soon as the outside has a clique
of order k:

1. Give color c to all outside pairs with at least one end in D.
2. Give color c to all remaining outside pairs, which lie in C.

Every proposed step succeeds on both sides. To check this, one added edge
can increase a clique maximum by at most one: remove an endpoint from any
new clique. Thus the outside alone never reaches b during these steps.
During step 1 a new clique uses a site of D, so it cannot meet A. During
step 2 a clique meeting A cannot use D. Since D is now a clique joined to
all of C, after each change in step 2 we have

    w(C) + |D| = w(C union D) <= k.

Thus a clique meeting A has order at most

    a + w(C) <= a + b - s - |D| <= b - 1.

This proves the claim. In particular, w(C) is still less than k.

### 2. Connect the outside to P

If t >= k, choose an inclusion-minimal subset U of D with w(C union U) >= k.
It exists by stage 1. It is nonempty because w(C) < k. Removing one site
reduces a clique maximum by at most one, so w(C union U) = k. This selection
also works when the outside already had a clique larger than k initially.

If t < k, take U = D. Then w(C union U) = t.

Give color c to all pairs between P and U. In G any new c clique contains
a site of U and a site of P. Its part in A is contained in P and has at most
s-1 sites, since p is not c. Its outside part lies in C union U. The order
is at most s-1 + min(k,t), which is less than b. Thus G accepts every step.

If t >= k, H must refuse a step. Otherwise P and a k-clique in C union U
would give a c clique of order b. This completes the toggle-only test.

### 3. If the outside is too small, use a plan test

Suppose t < k. A refusal in H already separates the parents. Otherwise,
in G a c clique that uses D has at most t+s-1 sites if it meets A, and at
most t sites if it does not. A clique avoiding D has at most

    a + |C| = a + t - |D| <= t + s - 1

sites. In H the whole outside and P form a clique of order t+s. Test a plan
with b-t-s new sites and color c on every contact involving a new site.
G accepts it and H refuses it. The plan adds no opposite-color violation.
This proves the test in all cases.

## Consequences for a part with uniform contacts from each outside site

Call A a module if each outside site has one color to all of A. The color
need not be the same for different outside sites. This condition is the
same in both parents. For each color c, use the parent in which p has color
c. Let a_c be the largest order of a c clique in A, and let s_c be the
largest order of one containing p. Put g_c = a_c - s_c.

For that color choose P of order s_c. Sites with the opposite color to A
form D. The test gives a necessary condition for concealment:

    number of sites with N to A <= g_Y,
    number of sites with Y to A <= g_N.

In particular t <= g_Y + g_N. These are differences of clique orders, not
extension heights. If a largest clique of each color can contain p in its
respective parent, even one outside site suffices to expose p.

**Size consequence.** Let n = |A| and t > 0. At least one gap must be
positive if p stays hidden. A largest clique for a positive gap omits at
least one endpoint of p. Its order is at most n-1. If only one gap is
positive, it is therefore at most n-3, since s_c >= 2. If both are positive,
choose a largest clique of each color in its respective parent. They share
at most one site: a shared pair would have to be p, the only differing pair,
and neither clique contains p. Hence a_Y + a_N <= n+1. Subtracting s_Y + s_N
of at least four again gives

    t <= n - 3.

This is a necessary condition only. It strengthens the uniform-cut result
in [profile_distance.md](profile_distance.md) for internal pairs.

## What this excludes

Replace each site of any colored graph by a nonempty part. Between two
parts use the color of the original pair on all contacts. Permit arbitrary
legal internal assignments. Every part is a module. With two or more parts,
at most one part can contain an independently hidden internal pair: two
disjoint parts cannot each exceed half the total order. With equal parts
none can. This conclusion is independent of the rule used for the combined
state. It does not cover a marked pair between parts.

The test also applies after every common accepted experiment. If a later
state passed the exposure test, prefix that test with the experiment to
separate the original parents. For example, consider additions that leave
A and its internal contacts unchanged and keep A a module. Each incoming
site with N to A increases the count limited by g_Y by one. Each with Y to
A increases the count limited by g_N by one. If p stays hidden, at most

    g_Y + g_N - t

such sites can coexist in addition to the initial t outside sites. This is
not a bound on unrestricted extension height: a new site can have mixed
contacts to A. For interleaved additions use the [plan simulation](profile_live.md).

## Recovery checks

For a specified pair, source and target consist of full legal ordered marked
states in which its toggle succeeds. F and R toggle that same pair. R(F(x))
returns x because the contact changes twice. F(R(y)) returns y for the same
reason from the target. Each preserves the other contacts, labels, order,
marks and rule. Refusals and read-only plan tests leave the state unchanged
in both directions. Reverse the accepted steps in reverse order. The word
of accepted steps specifies the route; no saved input graph is needed.

For an actual ordered addition the source includes the chosen legal row,
label and marks. The target is the corresponding ordered child. Reading the
last row and removing the last site recovers the source. Appending that row
and its data to the prefix recovers the target. Undo later changes first.
No original site is deleted. These are prose proofs, not Agda theorems.

**Unanswered:** Can a family with mixed contacts between individual sites
of different parts have both unboundedly many independent hidden pairs and
unbounded extension height as the rule varies?
