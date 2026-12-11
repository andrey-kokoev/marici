# BRNN / BNRN, higher comparison information, and Möbius transport: source review

## Question:

Where does prior research connect BRNN / BNRN, a possible dimension increase, C2×C2 transport, and a Möbius-type return?

## Answer:

Several close sources exist. They establish different results. No reviewed source proves a single theorem that BRNN forces a physical 2D-to-3D or 3D-to-4D transition and thereby a Möbius return. The strongest direct BRNN result concerns an extra joint comparison observable.

### 1. Literal BRNN / BNRN: a missing joint character

Primary source: `src/ledger/20261127-4352 Excel Swaps Can Survive Separately and Fail Together.md`, section 'What to retain, without fitting a count'. Exact record: `research/voevodsky/results/ramsey_literal_joint_comparison.json`.

Columns 1 and 4 keep their roles; columns 2 and 3 exchange roles. Let a=(14) and b=(23). These disjoint involutions generate C2×C2. The four recorded routes are identity, b, ab, a, with same-route contrast signs

    (+,+), (+,−), (−,−), (−,+).

The column operators satisfy I+ab=a+b. Therefore the route families {identity,ab} and {a,b} have the same operator sum. Their products of the two contrast signs differ: +1 on the first family, −1 on the second.

Among 35 four-route multisets, the operator sum distinguishes 25 classes; adding the same-route sign product distinguishes all 35. The source stresses that this product is not established as the final computed OR.

Interpretation in character coordinates: the route functions are 1, chi_a, chi_b, and chi_a chi_b. The joint product retains the fourth character that separate marginal readings omit. This is a concrete information-rank increase, not a proof that ambient space gains a dimension. If the total weight is fixed, the corresponding affine parameter count is one smaller.

### 2. C2×C2 transport of its own frame gives D8

Source: `research/chatgpt/ramsey/state_transport_d8_audit.md`.

A square position is (x,y) in F2². Add a frame bit f which selects the transport axis. The eight framed states form

    (C2×C2) semidirect C2 = D8,

where the extra involution s exchanges a and b. Thus sas=b. The composite q=as has q²=ab and order four. This is not C2³: the group law changes when the frame itself is transported.

The source constructs an exact equivariant bijection between eight framed positions and eight directed elementary square edges. The last edge retains which axis was used. This removes a twofold transporter ambiguity of the bare four-position square.

This is a model of added relational frame information. The source does not derive physical dimension, a forced fifth point, or a Ramsey threshold from it.

### 3. Actual BRNN strip: reciprocal operations and a moving-frame quarter-turn

Primary index: `research/chatgpt/ramsey/ramsey_brnn_common_frame_handoff.md`, sections 'Three-layer geometry' and 'Dualities'. Supporting code inspected, not run: `ramsey_strip_phase_moving_frame.py` and `ramsey_strip_reciprocal_move_squares.py` in the same directory.

Two reciprocal operations S,T satisfy

    S²=T²=1, ST=TS=r.

On the sixteen retained states their operation graph is four squares. Retaining the preceding edge gives 32 directed-edge states. Nonbacktracking in THIS operation graph forces alternation of S and T. A phase-dependent change of coordinates represents that alternation as persistent application of a quarter-turn F with F²=r.

The phase is retained; it is not inferred from vertex type. Applying S on one incidence type and T on another breaks 24 cross-incidences, so the whole comparison must be transported consistently.

The handoff also records a ten-cycle layer transfer with 3²=−1 modulo 10: two selected outer-cycle transfers reverse orientation; four restore it. The sign convention is additional unless supplied by the source.

These are finite frame/phase returns. They are not by themselves a proof of a Möbius bundle or of spatial dimension growth.

### 4. A precise 2D/3D-to-4D incidence result exists in a neighboring branch

Source: `research/chatgpt/ramsey/ramsey_quadratic_phase_to_incidence_2026-11-08.md`.

This uses the RGRG...00 row carrier, NOT the bare BRNN strings. Its four phases have a two-dimensional rotating carrier, or a fixed line plus that plane in the odd-length case. The four actual incidence columns in a supplied 13-to-17 constructor are linearly independent.

Neither a linear map from that 2D/3D carrier nor an affine map from its phase square can produce the four columns. A quadratic decoder supplies the extra alternating mode:

    1 + 2 + 1 = 4,
    Phi(c,s)=(c²+s²)M+cC+sD+(c²−s²)E.

The E mode changes sign under the quarter-turn. This is the closest explicit dimension-crossing calculation found. It is an increase of incidence-representation rank through a quadratic feature, not a physical spatial-dimension theorem. The old graph and its incidence orbit supply the decoder coefficients.

### 5. The genuine Möbius statement concerns channel monodromy

Sources:

- `research/voevodsky/the-cyclic-C2-bar-model-carries-a-mobius-channel-bundle.md`;
- `research/voevodsky/involutive-orientation-reversing-channel-monodromy-forces-a-mobius-summand.md`.

For two real channels, one circuit has the supplied signed exchange

    H = [[0,−1], [−1,0]].

It satisfies H²=I and det H=−1. The channel difference is fixed; the channel sum changes sign. The corresponding bundle over the circle splits as one trivial line plus one Möbius line. Neither of the two original channel labels is globally preserved; their unordered pair is.

This gives a precise meaning to returning to the same carrier with exchanged channel roles. The cyclic enhancement and signed channel coupling are substantive premises. Bare C2×C2 algebra does not force this holonomy. An order-four quarter-turn is also not the same operation as this involutive negative-determinant exchange.

### 6. Actual higher-cell crossings must retain their filler obligations

Sources:

- `research/chatgpt/ramsey/reflected_simplex_coherence_consolidated_2026-11-09.md`, sections 2–4;
- `research/chatgpt/marici_codim_one_pair_research_note.md`.

For the six retained arrows AB,BC,CA,AD,DB,BA, the opposite occurrence BA is not automatically the inverse of AB. The based reflection squares to conjugation by the retained return AB·BA.

If the original two triangles and both comparison faces are supplied as filled, the four faces form an S² boundary. The reflection quotient is RP². A 3-cell filling that boundary is still a further operation. If opposite occurrences are instead identified as one unoriented edge, the carrier changes; this is not a harmless redraw.

The codimension-one note separately shows why matching face data need not admit a higher filler, and why reversible higher comparisons need not select a unique filler. These are relevant 2-cell/3-cell and 3-cell/4-cell distinctions, not automatic increases of spatial dimension.

## Follow-up proof

`brnn_joint_character_and_return.md` derives the missing joint coordinate for arbitrary route weights and separates symmetric-product transport from exterior-area transport. It gives a conditional refinement: a quarter-turn on the contrast plane reverses its symmetric-product line. If that quarter-turn is the monodromy of an admitted base circle, the quadratic line is Möbius even though the plane bundle is orientable. In contrast, comparison signs obtained from a globally retained route value multiply to +1 on every closed walk of those full route states. The source-defined base circuit and its endpoint identification remain missing.

## Unanswered:

The missing bridge is a source-preserving transport of the actual BRNN joint comparison through its frame changes, with a computed return on the retained joint character. One must then distinguish identity, sign reversal, channel exchange, and order-four return. Only a derived orientation-reversing circle holonomy would justify the Möbius conclusion for that particular source.

No generators, checkers, optimizers, or catalogue searches were run for this review. Stored results and source proofs were read with their original scope limits retained.
