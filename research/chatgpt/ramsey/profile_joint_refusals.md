# Refusals for both colors in one reachable state

**Question:** Can the observer obtain certificates for both colors in one
state, instead of running the two experiments in [the reuse test](profile_reuse.md)
from separate copies of the parent?

**Answer:** Yes if N >= a+b-1, where N is the number of sites and b and a
are the prohibited orders for c and e. No assumption about the distribution
of contacts is necessary. With more sites we can require certificates for
both colors at many of the same sites. In particular, if the hidden contacts
have at least ab distinct endpoints, one reachable state has a hidden
endpoint with certificates for both colors. These are sufficient conditions.
The result does not require that every change outside the hidden set fail.

## 1. Keep the successful changes, but repeat the tests

Use the [contact language](contact_language.md). Fix the rule, site order,
labels and marks. Let P be the h independently hidden pairs on n old sites.
All assignments are legal, agree outside P and give the same answers to
all permitted experiments. First make any common legal ordered plan of t
additions, possibly none. Set N = n+t. The new states still agree outside
P and are indistinguishable: prefix any proposed test with the additions.

Specify a preferred color for any set of pairs outside P. Leave the other
pairs alone. Visit the specified pairs in a fixed order. If the current
common color differs from the preference, request an undirected toggle.
Keep each success. Repeat complete passes until one pass has no success.
The observer knows the common colors from the hypotheses and answers, not
from a report of a source color. Every successful request satisfies one
more preference. No later request changes that pair. Thus at most the
number of specified pairs can succeed. All assignments follow the same
route. A refusal in an early pass need not persist: a change of the other
color can remove its reason. **Only the last pass certifies simultaneous
refusals.** In that pass the state does not change.

Call a pair refused toward c if it has color e and the request to give it
c fails in the last pass. Use the reverse convention for e. For each pair
xy refused toward c, consider the assignment with P all e. A c clique D
of order b-2 certifies the refusal: all its internal pairs and all contacts
from x and y to D are c outside P. Thus this certificate works for every
assignment. Let S_c(D) contain all sites outside D with common c contacts
to D. By the assignment with P all c, every pair within S_c(D) is e outside
P. Otherwise two members with D violate the rule. So |S_c(D)| <= a-1.
Exchange c and e for the other certificates. These comparisons do not
change the state. All certificate contacts hold together, including in
any one actual assignment.

Select any collection of w_c distinct c certificates covering the last
pass refusals toward c, and likewise w_e for e. Use only certificates of
actual refusals. A site is covered toward c if it belongs to a selected
S_c(D), and likewise for e. This includes both endpoints of every refusal
in the corresponding direction. The selected sets may cover more sites.

## 2. Two refusals and a restriction on sharing

Choose b sites and prefer c on their internal pairs outside P. Choose a
sites and prefer e on their internal pairs outside P. The sets can share
one site when N >= a+b-1. They share no pair. At the end some pair in the
first set must be refused toward c: if all its preferences held, setting P
to c would violate the rule. The second set gives a refusal toward e by
the same argument with P set to e. These refusals hold in the same state,
not just at different times in an experiment.

For every c certificate D and e certificate E in that state,

    |D intersect E| <= 1,    |S_c(D) intersect S_e(E)| <= 1.

Two common sites would require both colors on the same pair, in the first
case inside the certificates and in the second case inside the groups they
serve. Consequently if J sites are covered in both directions, then

    w_c w_e >= J.

Assign one certificate of each color to each such site. The ordered pair
of certificates identifies the site. Moreover, if two of these sites form
a hidden pair, both coordinates must differ: no group contains a hidden
pair. This restriction would not follow from two different final states.

## 3. How to require coverage at the same sites

Choose any subset X of M sites, for example all hidden endpoints or all N
sites. Divide X into r nonempty rows of sizes l_1,...,l_r. This is a list
of preferences for an experiment, not a condition on the given contacts.
Prefer c within each row and e between rows. Omit P from the requests.
Use the repeated passes in section 1.

- In each row at most b-1 sites lack coverage toward c. Otherwise b such
  sites would give a c clique when P is c: each common e pair among them
  would have been refused toward c and would have covered both endpoints.
- At most a-1 rows contain any site without coverage toward e. Otherwise
  select one such site from each of a rows. Setting P to e gives an e
  clique: each common c pair between these sites would have been refused
  toward e and would have covered both endpoints.

Order the row sizes from smallest to largest. Put k = max(0,r-a+1).
At least k entire rows have coverage toward e. Thus the number J_X of
sites of X with coverage in both directions satisfies

    w_c w_e >= J_X >= sum_{i=1}^k max(0,l_i-b+1).

In particular r rows of length l >= b, with r >= a, give

    w_c w_e >= J_X >= (r-a+1)(l-b+1).

Use just rl sites if M is larger. Taking r=a and l=b proves the claim
about ab hidden endpoints. Taking r=2a and l=2b gives at least (a+1)(b+1)
sites covered both ways among 4ab chosen sites. Each count applies to the
one experiment with those preferences, not to all possible choices at once.

For a bound on hidden contacts themselves, take X to be all endpoints.
Let L be the lower bound on J_X for the chosen rows. At most M-L endpoints
lack one of the two certificates. If the largest number of hidden contacts
at one site is Delta, at least max(0,h-Delta(M-L)) hidden pairs have both
ends covered in both directions. For disjoint pairs Delta = 1. This count
uses only the union bound on pairs incident with the exceptional sites.

## 4. Recovery and limits

For each requested pair the admitted source of a successful toggle is a
legal full state with legal toggled state. The target is the latter state.
F and R toggle the same pair. R(F(x)) = x because the bit changes twice.
F(R(y)) = y for each admitted target for the same reason. A refusal is the
identity in both directions. Undo accepted requests in reverse order using
the specified requests and observed answers. The last state alone need not
identify the route. Preference lists and certificate choices are not moves.

For an ordered addition the source includes the chosen legal row, label
and marks. Read the last site's data and remove that site to recover the
source. Conversely append the recovered data to the prefix to recover the
exact child. Undo later changes first. Both round trips preserve the rule,
original sites, order, labels, marks and unaffected contacts. These are
mathematical proofs in prose, not Agda theorems.

**Unanswered:** Can one force both kinds of coverage at every hidden
endpoint? The experiment certifies only the remaining unsatisfied
preferences, not all pairs outside P. New sites can supply new certificates.
The product bound does not decide whether h and extension height can both
grow without bound as the rule varies.
