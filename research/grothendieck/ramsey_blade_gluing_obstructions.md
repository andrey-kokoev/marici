# Blade representation of the two gluing obstructions

Parents: CAT-CUT-03/04, the generic exterior matching results, ROUTE-EXTREMAL and ROUTE-GROWTH. These are exact representation lemmas, not a claim of a compressed decision procedure. No metric, Clifford product, optimizer, or graph checker is used.

## Setting and two different encodings

Retain K named arms A and named core points X with prescribed nonempty full supports S_x⊆A. Let H be the raw core glued from compatible proper-cut fillings, with global complementary edges installed as in CAT-CUT-02. In particular, every installed core edge joins disjoint supports; every proper-cut graph is triangle-free and satisfies its hereditary support-union independence bounds.

Use a fixed ordering of the names only to choose coordinate orientations. Let F=Q(t_xa : a∈S_x), a rational-function field with a distinct algebraically independent variable for every admitted point-arm incidence. Let V have arm basis e_a and W core-point basis f_x.

The full support blade is s_x=∧_{a∈S_x}e_a. It records all contacts at once. The contact vector is u_x=Σ_{a∈S_x}t_xa e_a. It offers one contact choice. Define the linear incidence map L:W→V by L(f_x)=u_x. These two encodings have different meanings and must not be interchanged.

## LEM-BLADE-01 — Top support product detects a boundary partition

For distinct core points x,y,z,

    π_K(s_x∧s_y∧s_z)≠0

iff their supports are pairwise disjoint and their union is A. A repeated arm factor annihilates the product. With no repeats, the grade is the size of the union; its K-part is nonzero precisely when the union is all K arms.

To detect obstruction A of CAT-CUT-03, apply this test only to triples whose three core edges are actually installed. Support blades alone do not assert those edges. Keep one separately indexed result per triple, rather than summing results over triples.

## LEM-BLADE-02 — Generic contact wedges detect support matchings

For distinct x₁,…,x_r,

    u_x₁∧…∧u_x_r≠0

iff the selected points can be matched to r distinct arms through their supports. The coefficient of each r-arm blade is a determinant. Its nonzero permutation terms correspond to matchings; distinct matchings have distinct incidence monomials, so they cannot cancel identically over F. At r=K, a surviving monomial identifies a bijection to the full arm set.

This is the earlier generic exterior matching lemma applied to the present gluing interface. Distinct formal coefficients are essential to this exact criterion; replacing all coefficients by one can introduce cancellation.

## LEM-BLADE-03 — A filtered top exterior map detects independent support bases

Define a coordinate idempotent P_(H,K):Λ^K W→Λ^K W. It fixes the basis blade f_Y when Y is an independent K-set in H, and sends it to zero otherwise. No inner product is required for this diagonal projector.

Then

    B_H=(Λ^K L)∘P_(H,K)

has a nonzero column exactly when H has an independent K-point support basis. The column identifies Y; a surviving determinant monomial identifies its support matching. Together they give the forbidden independent set {v}∪Y in the full rooted graph.

Test the whole operator for zero, not its value on a sum of basis blades. Different columns must not be allowed to cancel or lose their point identifiers.

## LEM-BLADE-04 — The two top-grade tests are complete AFTER proper-cut compatibility

Let T_H be the separately indexed family of top support products from LEM-BLADE-01, with non-triangle entries set to zero. Under the stated gluing hypotheses,

    full rooted graph is legal
      iff every entry of T_H is zero and B_H is the zero operator.

CAT-CUT-03 says only spanning triangles and independent spanning K-sets can remain. LEM-BLADE-01 detects precisely the former. CAT-CUT-04 proves that any independent K-set surviving the proper-cut tests has a perfect support matching; hence LEM-BLADE-02 makes its B_H column nonzero. Conversely a nonzero B_H column is an independent K-set and is forbidden with the root. This proves both directions.

Without the proper-cut assumptions, these top tests are not sufficient: a triangle supported on a proper subset has lower grade, and an independent K-set can fail the support-matching test while still violating the root-containing independence bound. Those cases must not be silently dropped.

## LEM-BLADE-05 — Named restriction and relabeling preserve the representation

For I⊆J⊆A let X_I={x:S_x⊆I} and use the same formal incidence variables throughout. The incidence maps L_I:W_I→V_I and L_J:W_J→V_J commute with the coordinate inclusions W_I→W_J and V_I→V_J. Their fixed-grade exterior maps therefore commute as well. Since H_I is induced from H_J, the independent-set projectors in a fixed grade agree on blades supported in X_I.

This provides compatible local linear maps, not a license to identify different top grades: the top grade of V_I differs from that of V_J. A relabeling transports the bases, incidence variables, installed edges, and witness indices. Vanishing/nonvanishing is unchanged; coordinate orientations may change signs but cannot change these tests.

## Scope and witness provenance

The algebra is a representation of the recorded carrier. It does not introduce contacts, choose a metric, or supply a physical meaning for a grade. The support blades retain contact sets; the generic linear map retains contact-choice incidence; the projector uses actual installed core edges. All three inputs are necessary for their stated roles.

The lemmas do not show that testing the operators is cheaper than retaining the original graph, that scalar traces suffice, or that the 30-core/nine-arm case is impossible. Their gain is an exact, witness-decodable representation of the two full-boundary failures with explicit restriction compatibility.
