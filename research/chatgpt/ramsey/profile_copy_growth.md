# Copies can increase the number of independently hidden contacts

**Question:** Can added sites support one another and also increase the
number of independently hidden contacts?

**Answer:** Yes, conditional on legality of a specified construction. Copy
the contacts of each old site to the other old sites. Within each group of
copies use any specified colors. If the resulting graph is legal, every
hidden pair of the parent gives independently hidden pairs between all
members of its two groups. No uniformity within a group is necessary.
This gives an exact construction test and a sufficient condition for joint
unboundedness. It does not supply a sequence of parents meeting that condition.

## 1. What it means to copy a site

Use the [contact language](contact_language.md) and the [toggle and plan
experiment](profile_toggle.md), including [actual additions](profile_live.md).
Fix the rule, ordered labels and marks. Observations report legality only.
The parent has independently hidden pairs P: all assignments on P are legal,
agree elsewhere and give the same answers to every permitted experiment.
Choose one assignment G. For each old site i use a nonempty group B_i with
i as its original member. Append the other sites with fresh labels in a
specified order. Give all pairs between B_i and B_j the color of ij in G.
Specify every internal contact in each B_i. Call the proposed child H.

Assume H is legal. Every prefix is then legal. We claim that the pairs

    P' = {xy : x in B_i, y in B_j, ij in P}

are independently hidden in H. In particular their number is

    h' = sum over ij in P of |B_i| |B_j|.

After the construction these bits may vary separately. The result is not
limited to assignments that keep the contacts between groups uniform.

## 2. Why the new bits are independent

Choose one representative in each group. The contacts on the representatives
are exactly those of G. View all remaining sites as a specified plan on G,
using the representatives as the old coordinates. All the plan contacts
are fixed at their values in H. For a hidden pair ij of G, the plan succeeds
both on G and on G with ij toggled. The two children differ only at the
representative pair. They remain indistinguishable: otherwise prefix the
separating experiment with this plan.

This argument compares tests, not physical changes of labels, order or
marks. To translate a proposed test on H, address old coordinate i as the
chosen representative and address every other site by its specified plan
coordinate. Translate all pair requests and columns of later rows by that
bijection. Keep each later addition in sequence. Legality depends only on
colors and the rule. Thus answers agree step by step. The inverse address
map restores every request. If the experiment permits undoing additions,
only permit undoing those made by the test after H was formed. No test on
H can remove a site already present in H. The comparison never requires an
observer to exchange or remove original sites. It would not apply to a rule
that made legality depend on age, labels or marks.

For any xy in P' choose x and y as representatives. This proves that H and
H with just xy toggled are legal and indistinguishable. To combine the
single-pair conclusions, suppose a legal sequence from H changes some of
the bits. Replay the same sequence from H with xy toggled. It succeeds by
indistinguishability. Its endpoint differs at exactly xy, and the endpoints
still give identical answers to every continuation. Thus one more bit can
be changed at the endpoint. Induction and transitivity give all assignments
on P'. This proof needs no symmetry between members inside a group.

The statement concerns identification from the child as a new starting
state. An observer who specified a row can remember its bits. The theorem
does not erase that record or turn a specified row into an unknown row.

## 3. An exact test for legality

For color c let b be its prohibited order. Write w_i for the largest order
of a c clique inside B_i, at least one. A c clique of H meets a c clique of
indices in G. Conversely, choose a largest internal c clique in each group
of any such index clique. Their union is a c clique in H. Thus the test is

    sum of w_i over i in Q <= b-1 for every c clique Q of G.

Use both colors with their own weights and orders. These conditions are
necessary and sufficient, not just a count of contacts.

There is a useful consequence for one color alone. Let G0 have P all of the
other color and G1 have P all c. Use arbitrary positive integer weights w_i.
Give each group w_i sites, all internal contacts c. The other color then
uses at most one site per group and is automatically legal. If the weighted
test passes on G0, section 2 permits changing all pairs above P to c. Thus
it passes on G1. The reverse implication is inclusion. Hence **the same
positive integer weights pass on G0 and G1**. Failure of this implication
would expose a supposed hidden family. This does not assert equality of
weighted clique orders above the threshold.

## 4. One endpoint: an exact number of copies

Let m_c(i) be the largest order of a c clique through i in G0, with the
singleton allowed. Put

    L_c(i) = b-1-m_c(i).

One may append exactly L_c(i) extra copies of i with all contacts within
its group colored c, and no more by this prescription. Each additional
copy increases the largest c clique through the group by one. Other
c cliques do not change. The other color uses at most one member. Section
3 shows that m_c(i) is the same in G0, G1 and every intermediate assignment:
the maximal allowed weight at i with all other weights one determines it.

Let d_P(i) count the hidden pairs incident with i. For each integer k from
zero to L_c(i), the child with k extra copies has

    h' = h + k d_P(i),      extension height >= L_c(i)-k.

Indeed, the rest of the copies form a single legal simultaneous plan. Since
the enlarged family is hidden, that same fully specified plan works for all
its assignments. It need not copy the modified rows in those assignments.

Take k = floor(L_c(i)/2). If a sequence of rules and parents has a hidden
endpoint i with L_c(i) tending to infinity, then both the number of hidden
contacts and the extension height tend to infinity. This sufficient condition
needs only **one** hidden contact in each parent. For any fixed parent,
L_c(i) is a lower bound on extension height, not an upper bound on general
additions. The [copy test at saturation](profile_saturated_witnesses.md)
is the zero-room case when no addition of any type is possible.

### Both colors inside one group

There is also an exact test if the contacts to all other sites are copied
but the group can have arbitrary internal colors. Let e be the other color.
Define L_e(i) by the same rule using its prohibited order. Section 3 says
that the group must avoid a c clique of order L_c(i)+2 and an e clique of
order L_e(i)+2. These are the only restrictions on the group. Thus the
largest possible number of **extra** sites in this one group is exactly

    R(L_c(i)+2, L_e(i)+2) - 2.

One site is the original i. Take any legal group of maximum order and add
its other sites in any specified order. Section 2 applies to every prefix.
Consequently unbounded growth of a single group at a hidden endpoint is
possible if and only if at least one of the two gaps is unbounded across
the proposed parents. If both gaps are uniformly bounded, the displayed
Ramsey number is bounded. If one is unbounded, the single-color construction
already suffices along a subsequence.

## 5. Two endpoints: a necessary inequality

Take uv in P. In G0 no c clique contains both endpoints. Therefore the two
individual maxima L_c(u) and L_c(v) can be used at once: no test clique in
G0 charges both increases. Section 2 then permits all contacts between the
two groups to change to c. Let r be the maximum order of a common c clique
outside u,v joined to both in G1, allowing zero. The two whole groups and
these r sites must still have order at most b-1. Thus

    L_c(u) + L_c(v) + r <= b-3,
    m_c(u) + m_c(v) >= b+1+r.

In particular large copy counts at one end require large c cliques at the
other. This inequality applies separately in both colors. More generally,
any set of sites pairwise outside color c in G0 can use all its individual
copy counts simultaneously. The selected groups may therefore include both
ends of many hidden contacts. The weighted test on G1 must still hold.

## 6. Recovery

The admitted source for each addition includes the chosen legal row, label
and marks. The target is the ordered child with that last site. Reading the
last row and data and removing the last site recovers the source: R(F(s))=s.
Appending the recovered data to the prefix recovers the target: F(R(t))=t.
Reverse a block in reverse order. For a successful toggle between two legal
states the reverse toggles the same specified pair. R(F(s))=s because the
bit changes twice. F(R(t))=t for the same reason. Refusals and read-only
tests are the identity in both directions. Undo later changes first. These
laws preserve the exact rule, labels, order, marks and all unaffected pairs.
The representative comparisons are proofs, not moves. These are mathematical
proofs in prose, not Agda theorems.

**Unanswered:** Can the gap b-1-m_c(i) at a hidden endpoint grow without
bound as the rule varies? A positive answer suffices for joint unboundedness.
A negative answer would restrict this construction, not all possible plans.
