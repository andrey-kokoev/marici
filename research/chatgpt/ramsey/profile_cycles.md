# Legal cycles and prescribed graphs of shared records

**Question:** Can a legal cut have one private record per probe and a cycle
of shared records, with no other records in that component?

**Answer:** Yes, for every length k >= 3. In fact any finite simple graph on
k >= 2 probes can specify the shared pairs. There is one extra isolated probe
outside the prescribed graph. It is not the rejecting sentinel.

## The contact construction

Use [h+1,3], Y first, N as the target colour, and grade one. Let the N graph
be bipartite on sides L and R of size h each, with a cycle through all 2h
sites. All other contacts are Y. Write B_i for the left neighbours of right
site i. The N graph has no triangle. An independent set has size at most h
on the spanning cycle. Equality requires alternate sites, so the only Y
cliques of size h are L and R. This proves legality.

A new site must have an independent N neighbourhood meeting both sides.
These conditions are sufficient as well. Thus the minimal N cores are exactly
nonedges K={a,i} with a in L, i in R and a outside B_i. For a fixed core,
a demand D fails exactly when K union D contains an N edge.

These statements also hold for the transferred grade-one bounds. Add a right
site last. Old N edges are forbidden by the old one-row bound. Edges incident
to the new site are forbidden by the triangle test. On the Y side the old
bound excludes L. The higher bound on the new site's Y neighbours excludes
the other h-1 sites of R as a common Y neighbourhood of two Y-linked rows.
Thus the complement of any allowed Y neighbourhood meets both sides. Every
independent N set meeting both sides gives an actual legal extension, so the
bounds cannot remove it. In particular the complement of each nonedge core
is maximal on the Y side. A larger independent candidate core contains a
nonedge core, so its complement is not maximal. We do not need the transferred
N bound to be exact on demands that contain no core.

## Calculate the reduced rows

Leave only the demand bits of a target set T contained in L unread. Read all
counts and all other demand bits. Every live prefix has exactly one core.
For this core K={a,i}, minimal demands are the single neighbours of either
endpoint and the N edges that contain no such neighbour. This follows by
minimizing the sets e minus K over N edges e.

Write P_x for the suffix with only target x set. Write E for the empty suffix.
No minimal demand contains two targets. The complete list of live signatures is:

* With no examined demand, the probes P_x for x in B_i intersect T.
* With examined demand {j} on the right and a outside B_j, the probes P_x
  for x in (B_j minus B_i) intersect T. Such an a exists exactly when
  B_i union B_j is not all of L.
* If the examined demand is itself minimal, the signature is {E}.

Drop empty lists and merge equal signatures. The first case requires B_i
not equal to L. In the second case a in B_j would make {j} minimal instead.
Any other examined nonempty demand cannot extend to a minimal demand with a
target bit. The singleton {E} occurs because a has a right neighbour. Thus E
is a live isolated column, while rejection has the all-zero signature.

## Short construction for cycles

For k >= 4 take h=k, T=L and B_i={i,i+1} modulo k. The first case gives the
cycle pairs. The second gives no new pairs, and gives every singleton: two
adjacent pairs have union of size three, so there is a left core endpoint
outside their union. The plain six-site cycle fails this last test for k=3.

For k=3 take h=4, T={0,1,2} and the following four neighbourhoods:

    {0,1,3}, {1,2}, {2,0}, {3,0}.

A spanning cycle uses successive left sites 0,2,1,3,0 with right indices
2,1,0,3. Projection gives all three pairs and the singleton 0. Subtract the
last neighbourhood from the first and third to obtain singletons 1 and 2.
Both unions omit a left site. No other nonempty patterns are possible.

Each target probe now accepts its private row and its two incident pair rows.
All k probes are mandatory. The connected component has 2k rows, costs k and
saves k. It attains the [size-three bound](profile_savings.md). The complete
cut has 2k+1 live rows and k+1 mandatory probes, including E. The saving is
still k. Support size counts reduced live rows, not prefix multiplicities.

## Any simple graph of pairs

Let H have k >= 2 vertices and m edges. Set h=2k+m. Arrange the left sites in
a circle, alternating each target with a distinct auxiliary site. After the
last auxiliary site insert m more auxiliary sites before the first target.
Put a right site in every gap and join it to the two adjacent left sites.
This forms the required spanning cycle. There are m consecutive gaps between
auxiliary sites. Assign one edge of H to each. Join its right site also to
the two targets of that edge.

Each projected neighbourhood is now a singleton or a prescribed pair. Each
occurs in the first case because all neighbourhoods are proper (size two,
or size four with h >= 5). Subtraction can add only singletons, not new pairs.
Hence the target signatures are **exactly** the vertices and edges of H.
The result concerns the reduced incidence, not arbitrary weights.

For vertex x, the probe support is 1+degree(x). The target part has k+m rows,
k mandatory probes and saving m. In particular a regular graph of degree d-1
attains the bound 2r <= (d+1)k on its target part. Conversely, equality forces
one private row per probe and all other rows of weight two, with every probe
used d times. Distinct rows give distinct pairs. Thus regular simple graphs
classify the equality patterns on the selected probes, and each has a legal
realization as the target part of a cut. This does not classify all legal cuts.

## Verification and limits

[check_profile_cycles.py](check_profile_cycles.py) constructs the parent
one-row and Y two-row data and checks the transferred grade-one bounds for
cycles k=3 through 6 and the padded one-edge graph. It enumerates minimal
words, compares their row signatures with the prediction, feeds those live
prefixes to the joint classifier and checks weights, support sizes and the
mandatory family. This checks the specified cut, not an entire sweep. For
all 1,098 labelled simple graphs on two through five vertices it separately
checks the projection rule on the constructed neighbourhoods. These latter
checks do not enumerate contact bounds. The general proof is mathematical,
not formalized in Agda.

**Follow-up:** [Exact incidence realization](profile_incidence.md) uses the
empty core to realize every reduced live table. No additional shared records
are necessary, even for triples and larger sets.
