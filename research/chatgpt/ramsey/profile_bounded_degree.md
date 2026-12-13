# A fixed limit on contacts to each other part

**Question:** Does the obstruction for matchings extend to every fixed
limit d on contacts of one color to each other part?

**Answer:** Yes for sufficiently large parts. Fix an integer d >= 1 and
select color c with prohibited order b >= 2d+2. Let e be the other color,
with prohibited order a <= b. Use at least two nonempty parts. Each site
has at most d contacts of color c to each other part. There is no such
limit inside a part. If every part has at least

    max(b-2, R(b,d) + d(a-1))

sites, no internal pair can stay hidden. Here R(b,d) is the least order
that forces a c clique of order b or an e clique of order d. The result
is not a claim that this size is necessary. It does not extend the size
b-2 from the [matching theorem](profile_two_colors.md) to every d.

For [b,b] and d = 2, the sufficient size is 3b-2 because R(b,2) = b.
For each fixed d >= 2 the sufficient size grows at most as a polynomial
of degree d-1 in b. The proof uses the two colors in different steps.

## 1. Too few parts expose the pair

Let m be the number of parts. Assume md < b. Compare legal states G and H
that differ only at p = uv inside part A. The color of p is e in G and c
in H. Keep the labels, order, marks and rule fixed. For this step only,
we need just one other part B with at least k = b-2 sites. All remaining
part sizes, including that of A, are unrestricted.

We use undirected toggles on pairs whose common color before the step is e.
The hypotheses specify the sequence. The observer does not read original
colors. A change to c cannot create an e violation.

### Prepare a clique inside B

As long as the contacts between parts do not change, a c clique that meets
at least two parts has at most d sites per part. A site in a different
part gives this bound. Its total order is at most md < b.

Choose k sites in B. Try to give all their mutual contacts color c. If
all changes succeed, use those sites as Q. On the first refusal, the
refused pair has k common c neighbors that form a c clique. They must all
lie in B by the preceding count. Use those neighbors as Q instead. Both
states give identical answers in this stage. The observer can calculate a
witness from the hypotheses and successful changes. No report of the
reason for refusal is necessary. This step handles violations wholly
inside B rather than assuming that a chosen set can always be completed.

### Select Q to control the remaining contacts

Let D contain the sites in B with c to u or v. Then |D| <= 2d <= k.
Among all c cliques of order k in B after preparation, choose Q with the
largest possible |Q intersect D|. Existence follows from the previous step.
This selection changes no contact.

Give color c to all missing pairs between {u,v} and Q. Suppose a new
prohibited c clique K of order b results in G. It uses a changed pair xy
with x one endpoint and y in Q. It cannot use both endpoints because p is
e in G. There are three cases.

1. K meets a third part. A site there sees at most d sites in each of A
   and B in c. Each other part contributes at most d sites because x's
   contacts to it did not change. Thus |K| <= md < b.
2. K lies in A union B and has a second site in A. That site is not an
   endpoint. Its contacts to B did not change, so K has at most d sites
   in B. The site y sees at most d original c neighbors in A and at most
   one additional endpoint in K. Thus |K| <= 2d+1 < b.
3. K lies in A union B and x is its only site in A. Its b-1 = k+1 sites
   in B must lie in Q union D. This set contains at most k-|Q intersect D| sites
   outside D. It therefore has at least |Q intersect D|+1 sites of D.
   Since |D| <= k, remove a site outside D from those k+1 sites. The
   remaining k sites form a c clique in B with more sites of D than Q.
   No internal contact of B changed in this stage. This contradicts the
   choice of Q.

Thus G accepts every change. In H the two endpoints and Q would form a
prohibited clique. Some step must fail in H. This proves exposure using
only old toggles. In particular, if a second part has at least b-2 sites,
concealment requires

    md >= b.

This part of the proof does not use a bound on a or an internal Ramsey
number. It does not assume that the contact limit still holds after the
observer changes contacts between A and B.

## 2. Too many large parts violate the other rule

Call a part large here if its size is at least R(b,d) + d(a-1). Suppose
there are at least ceil(a/d) large parts. We construct an e clique of
order a in the original state, without any changes.

Start with the empty selection. At size t < a, take a fresh large part.
At most dt sites in it have c to a selected site. At least R(b,d) sites
remain. Among these sites there is no c clique of order b by legality.
Thus there is an e clique of order d. Take min(d,a-t) of its sites. All
have e to every previous site. After at most ceil(a/d) parts the selection
has order a, contrary to legality.

Consequently if all parts are large, legality requires md < a. For a <= b
this contradicts md >= b from section 1. Each large part has at least b-2
sites when d >= 2 because R(b,d) >= b. For d = 1 the expression is a,
which can be smaller than b-2 if a < b. The size condition for section 1
must then be imposed separately, as specified below.

## 3. Size, growth and scope

Use the uniform sufficient size

    max(b-2, R(b,d) + d(a-1)).

For equal orders or d >= 2 this is the Ramsey expression alone. For d = 1
and unequal orders the maximum keeps the required second part available.
The elementary bound R(b,d) <= binomial(b+d-2,d-1) follows by splitting
the other sites at one site according to its two contact colors. The
recurrence is R(b,d) <= R(b-1,d) + R(b,d-1), with either argument 1 giving
1. Pascal's identity gives the bound by induction. Thus no table of Ramsey
numbers is needed.

For unequal part sizes, if a second part has at least b-2 sites, a hidden
pair requires at least ceil(b/d) parts in total, but at most ceil(a/d)-1
parts can be large. If a <= b, at least one part must remain below the
large threshold. At any common reachable state the same tests apply if the
partition satisfies their hypotheses. Otherwise append the distinguishing
toggles to the common experiment. With a fixed partition and the contact
limit preserved, at most ceil(a/d)-1-L further parts can reach the large
threshold if L are already large. This does not bound additions to a part
that is already large or additions that break the contact limit.

## Recovery

A successful toggle changes one bit. Toggle it again for the inverse.
R(F(x)) = x and F(R(y)) = y because the same bit changes twice. A refusal
is the identity. Reverse the accepted steps in reverse order. No original
site is removed. All other contacts, labels, order, marks and rule are
preserved in both round trips. The selections in the proof are not state
changes. For a preceding ordered addition the source includes the chosen
legal row, label and marks. Reading the last row and removing the added
site recovers the source. Appending the recovered data to the prefix
recovers the child. Undo later changes first. These are mathematical proofs
in prose, not Agda theorems.

**Unanswered:** Is a linear size sufficient for every fixed d? Can the
number of independently hidden pairs and the number of simultaneous new
sites both grow without bound for general mixed contacts? The obstruction
does not cover a marked pair between parts.
