# When can two intersection profiles share one state?

**Question:** Do equal present outputs suffice? **Answer:** No. The exact
criterion is equality of the minimal failures on **pairs**: a demanded
neighborhood and a multiset of further cores. This criterion can merge
unequal profiles. It also gives a direct update after each core choice.

Use the [cover calculation](partner_cover.md) for a fixed color c, label set
V, transferred bounds B_j and available cores. Keep the same grade limit
T = r_c - 2. Compare profiles at the same positive depth s with h = T - s
positions left. A continuation is any multiset of at most h available cores.
Repetition matters. Its order does not. Compare the full family of maximal
outputs after each continuation, including the empty one. This is an internal
calculation for one fixed table, not addition of a site to the graph.

## A difference can stay hidden until the last grade

For [3,k], k >= 5, start with a,b joined in N. Add site e with ae=Y and
be=N. Use no extra reference restrictions. Take c=N and T=k-2. The exact
maximal Y neighborhoods are ab and be. Their complements give cores {e}
and {a}. For grades j < T the N bound is V={a,b,e}. At grade T the bounds
are ae and b. Indeed on the old pair ab a block joined entirely in N to
both sites passes below T, and at T it can join only one site in N (join
the other in Y). Apply the transfer formula with P_N={b}. At T-1 the higher
bound b still covers P_N, so V remains possible. At T the new site can
share an N-neighborhood with a but not b.

Until T every core choice has sole maximal output V. At T only the full
intersection matters. If all choices are {a}, it is {a}, so only ae is
possible. With both types present it is empty, so both ae and b are possible.

* Under [3,5], compare histories (a,a) and (a,e), writing a for {a}.
  Both give V. Append a. The outputs are {ae} and {ae,b} respectively.
* Under [3,6], histories (a) and (e) agree after every single addition.
  Appending (a,a,a) separates them. In general the shortest separating
  continuation of these histories has length k-3. No constant lookahead
  works across all k.
* Under [3,6], (a,a,e) and (a,e,e) have different second levels, {a} and
  {e}. They already contain both types. They agree now and after either
  possible final core. Unequal profiles can therefore share one state.

## The exact finite comparison

A test (D,m) asks if D is contained in an output after appending multiset m.
Order tests by inclusion of D and componentwise comparison of multiplicities.
Failure passes to larger tests within the horizon: adding demands or positions
cannot repair a failed group. Let Q(H) be the minimal failing tests for H.

    H and G give equal outputs after every continuation iff Q(H) = Q(G).

Indeed every failure contains a minimal failure since the domain is finite.
The accepted D for each m form the downward closure of the maximal outputs.
Thus equality of the bases gives identical outputs, and identical outputs
recover exactly the same minimal failures. An empty output family differs
from a family with one empty member. The former rejects even D empty.

## Calculate the basis from the profile

Let F_j be the minimal sets not covered by B_j, as in the transversal
formula. Write I(m) for the intersection of the cores in m, with I(0)=V.
Use H_0={V}. Generate the following pairs and remove dominated pairs:

    (F minus (A intersect I(m)), m)

    0 <= i <= s, A in H_i, |m| <= h, 1 <= j = i + |m| <= T, F in F_j.

A violating group uses i past positions and some of the new positions m.
It fails if its intersection together with D contains F. The displayed
set difference is exactly the smallest D that makes it fail. A larger past
intersection gives a smaller demand, so the maximal representatives H_i
suffice. Conversely every displayed pair has that group as a witness. This
calculation does not require the original ordered history. At depth zero
use only i=0 to initialize the basis for subsequent positive depths; the
empty history then has no failed demand.

## Update without a profile

After appending core K, subtract one copy of K from the multiset of each
pair if present. Leave D unchanged. Discard pairs longer than the new horizon
h-1. Remove dominated pairs again. This is the exact new basis because

    m <= n + [K] iff (m minus one K, floored at zero) <= n.

To read the present output, take just pairs with empty multiset. The maximal
outputs are complements of minimal hitting sets of their demand components.
Thus equality of bases persists under each common core addition. Any relation
that preserves the present output and persists under all additions implies
equality of bases by induction. This is the coarsest such equivalence at a
fixed depth. Computing the basis may still require many multisets; a smaller
number of equivalence classes does not imply a cheaper algorithm.

## Verification

[ProfileFuture.agda](ProfileFuture.agda) proves abstract minimality, recovery
up to mutual inclusion, and the prefix update given the two residual-order
implications. The finite profile formula and the multiset identity are
mathematical deductions. [check_profile_future.py](check_profile_future.py)
initializes at depth zero and updates the basis. It compares every present
demand and the full same-depth equivalence partition with the independent
profile recurrence for three-site examples under [4,4], [3,5] and [3,6].

**Follow-up:** [Count eligible core occurrences](profile_counts.md) initializes
one rule per forbidden set and represents the minimal pairs without listing them.
