# Minimum probes without the table of pair differences

**Question:** Which continuations suffice to identify a record at a fixed
[joint cut](profile_joint.md)? **Answer:** Split unresolved groups only.
The exact search needs one unresolved pair at a time. For probes that accept
at most two live records, there is also a graph packing formula.

## One covering operation

Let U be the outstanding requirements. An action p meets the requirements in
H(p). A family S succeeds iff its union of hits contains U. Thus

    {p} union S covers U  iff  S covers U minus H(p).

Equivalently, S must hit every edge E(u)={p : u belongs to H(p)}. These are
three uses of the same incidence operation, not an identification of the
underlying graphs:

| Problem | Requirement u | Action p | Hit |
|---|---|---|---|
| Repair by deletion | forbidden set | remove a label | label belongs to set |
| Maximal observation for fixed cores | residual prohibition | omit a demand label | label belongs to residual set |
| Identify a state | two distinct records | test a continuation | answers differ |

For observation take complements of the minimal omission sets. For probes,
use the reduced column masks, not only the probes retained by the first
refinement. Include one rejecting sentinel with all answers zero. This is a
required reference even if the rejecting prefix class has weight zero. It
forces every live row to have a nonzero signature. Probe costs are one;
class weights count choices, not costs. We seek one fixed family, not an
adaptive decision tree.

## Exact search

Erase each column in turn from the full row signatures. A collision means
that every separating family must use the column. Conversely, if there is no
collision, all other columns together suffice. Select the forced columns and
group rows by their answers. Keep only groups of size at least two.

Let B be this partition of unresolved rows. Choose any two x,y in one group.
For each probe p that distinguishes them, split **every** group by p. Discard
empty groups and singletons. Call the result B/p. Then

    f(empty) = 0
    f(B) = 1 + min over p separating x,y of f(B/p).

Every solution must contain some such p. After selecting it, the residual
requirements are exactly the pairs still in a common group. Conversely every
completion of B/p works with p. Each step strictly decreases the sum of
(group size minus one). The unresolved partition alone determines the
remaining problem. Reuse results for equal partitions. A previously selected
column is constant on each remaining group and cannot be selected again.

For one optimum, retain one shortest solution per partition. To get all
optima, take all shortest sets and remove duplicates. For **inclusion-minimal**
solutions, take the union of the branches and remove all proper supersets.
These are different tasks. Any minimal solution containing p must have a
minimal remainder in B/p; a smaller remainder would contradict minimality.
The search can still require exponentially many partitions or answers. It
never needs to prepare the complete difference hypergraph.

If an optimal class family T uses columns of weights w_j, it gives exactly
product over j in T of w_j concrete families. A minimum family never uses two
copies of one column. Sum the products over distinct optima. One can obtain
actual suffixes by repeating the shared score calculation on the live row
representatives and saving a witness for each requested mask.

## Probes of size at most two

Suppose there are r live rows and all columns contain one or two rows. Assume
the full family separates the rows and rejection. Use the rows as vertices.
Two-row probes are ordinary edges. Singletons mark individual vertices.
Let nu be the maximum number of vertex-disjoint paths of length two in the
available graph. Paths need not be induced. Then

    minimum probe count = r - nu.

**Lower bound.** Consider the connected components of the selected ordinary
edges, including isolated vertices. A component of size t that uses a singleton
costs at least (t-1)+1=t. Without a singleton it costs at least t-1. In the
latter case it must have at least three vertices: an isolated row would agree
with rejection, and the ends of an isolated edge would agree with each other.
Each component that saves one probe contains a three-vertex path. These paths
are disjoint, so at most nu probes can be saved.

**Construction.** Select two edges of each path in a maximum packing. In each
available connected component of size at least three there is at least one
selected path, or we could add one. Attach unassigned vertices one at a time
by one edge to an assigned vertex. Never join two existing trees. Each tree
has size at least three. Every row has a nonempty set of selected incident
edges. Two distinct rows could have identical such sets only if their sole
incident edge joined them, which would be an isolated edge. An available
one-vertex component requires its singleton. A two-vertex component requires
at least one singleton by the separation assumption; select it and the edge.
These small components cost their full size. The construction saves one probe
per path. This identity does not assume that maximum packing is cheap.

## Crown family: exact number and size of the solutions

Use the [crown configuration](profile_width.md) for [3,2n], n >= 3, stopped
at grade n. Put all demand bits before all counts. Take the cut immediately
after those bits. The live records are the empty demand and every nonempty
subset of either side. There are r=2^(n+1)-1. The two full sides are hubs X,Y.
For each nonempty proper index subset S write A_S,B_S for its two copies.
The columns are:

* one singleton on the empty demand (all occurrences of one whole-side core);
* the hub edge X--Y;
* for each S the three edges of X--B_S--A_S--Y.

Indeed with no whole-side core, the support S of the matched cores gives the
middle edge. With one whole-side type and nonempty S, one demand becomes the
full opposite side. With both types or with full matched support, both are
full. An empty demand removes the competing full demand by minimality.
All these cases occur. If |S|=s, the middle column has weight C(n-1,s-1),
each outer column C(n-1,s), the singleton 2 and the hub edge 1+C(2n-1,n-2).

There are k=2^n-2 paths between the hubs. Every three-vertex path uses a hub.
Two disjoint paths exist, so nu=2. Equivalently each long path needs at least
two edges: otherwise an internal vertex is uncovered or an isolated edge has
identical endpoints. Taking both outer edges on every path and the singleton
works. This gives an explicit optimum for all n:

    minimum = 2k+1 = 2^(n+1)-3.

For a minimum solution choose two of three edges per path and no hub edge.
Of the 3^k choices, a hub fails if it has no incident edge (one choice) or
its only incident edge leads to a leaf (k choices). For one hub to fail,
all paths must attach to the other hub, except possibly one with both outer
edges. The two failure cases for opposite hubs are disjoint for k>=2.
Thus there are 3^k-2(k+1) minimum class families. Each invalid choice becomes
inclusion-minimal on adding the hub edge. No path needs all three edges:
removing its middle edge leaves the same hub incidences and changes no leaf
at a hub of degree one **unless** that hub was attached only by that path.
In this exceptional case keep the middle edge and the outer edge at the
low-degree hub instead. The other hub has at least k-1 other incident edges
(all other paths attach to it). If the hub edge is present, the middle edge
can always be removed. For k>=6 this proves that exactly 3^k families are
inclusion-minimal.

At n=3 the minimum is 13, compared with 14 probes retained during refinement.
There are 715 minimum class families, 729 inclusion-minimal class families,
and 125,824 concrete minimum families. At the very next cut all 26 available
columns are mandatory. Changing the cut changes the identification problem.

## Verification

[ProfileProbes.agda](ProfileProbes.agda) proves the generic projection and
realization after one action with decidable hits, the branch witness and the
equivalence between remaining together and equal Boolean answers. The finite
optimization, packing and counting arguments are mathematical proofs.
[check_profile_probes.py](check_profile_probes.py) compares the solver with
independent deletion search on 6,699 small cuts and both six-site crown orders.
It checks the packing formula by subset optimization on all 28,612 separable
systems with zero through five live rows and distinct nonempty probes of size
at most two. It checks the crown incidence weights directly for n=3 through 7;
full probe enumeration for this family is tested at n=3 only.

**Follow-up:** [Independent savings](profile_savings.md) gives the general
packing identity and legal reverse crown cuts with unbounded savings in one
connected group.
