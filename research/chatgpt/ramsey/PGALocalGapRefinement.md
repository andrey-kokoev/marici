# Candidate law: directed gap refinement

Specification before implementation. This is a candidate, not an admitted solution. Do not change this law in response to the audit.

Inputs: the directed frame segment `p,q`, the supplied axis, and the ordered state. Use the existing `midpoint`, signed right-angle `turn`, `same`, and `congruent` operations. Use list traversal, site membership, and evidence constructors. Do not read a grid bound. No fitted lengths, coordinate literals, shape recognizers, old scripts, or audit operations.

Treat `p` and `q` as the ends of the traversal, not as additional stored sites. Each consecutive pair `l,r` in the traversal `p, sites..., q` authorizes one insertion between those traversal entries. Insert the result of rotating `l` about `midpoint l r` by a right angle. Use the positive turn for east and the negative turn for north. Thus the two half-segments form a handed right-angle refinement of the directed gap. Keep the old entries in order. Do not filter collisions to fit a destination. A collision is a defect, not a reason to switch constructions.

The mark stays unchanged. On distinct stored points, write `yes` if their segment is congruent to the frame segment and `no` otherwise. All other queries are `missing`. This specifies a canonical input relation for each support, including the blank relation for the empty support. On that domain the update preserves the color of old stored pairs: size and list position are not arguments to congruence. Frame marks are inputs, not extra fields in the state.

Reverse on a reached child: each gap emitted one entry before the next retained entry. Remove the first entry of each pair in order, and remove the final insertion. Reconstruct the relation by the same metric rule on the retained sites. Neither axis needs a stored parent to identify a write: the axes differ only in the sign of the turn, not its position in the list. No inverse claim is made for arbitrary noncanonical functions. The reverse does not choose a construction based on the length of the list.

Conformance checks, separate from the endpoint test: inspect the transitive dependencies of the two moves; verify that only the axis determines the handed turn; verify that every gap uses the same insertion and every queried pair uses the same metric predicate. Then check the inverse and both endpoint obligations without altering the specification.
