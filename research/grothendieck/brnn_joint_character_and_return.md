# BRNN joint comparison and return: three proof steps

## Question:

Can the literal BRNN / BNRN comparison determine its joint sign, transport that sign through a frame exchange, and force a Möbius return?

## Answer:

The column model gives an exact joint observable. It also gives a conditional link from a quarter-turn to sign reversal on a quadratic line. Neither result derives the required closed comparison circuit from the bare rows.

This note uses algebraic proofs. No graph generator, independence checker, optimizer, or certificate search was run. The proofs are not mechanized.

## 1. Source and assumptions

Read sources:

- `src/ledger/20261127-4352 Excel Swaps Can Survive Separately and Fail Together.md`;
- `research/voevodsky/checkers/ramsey_literal_joint_comparison.py` (read, not run);
- `research/chatgpt/ramsey/state_transport_d8_audit.md`;
- `research/chatgpt/ramsey/ramsey_brnn_common_frame_handoff.md`;
- `research/chatgpt/ramsey/ramsey_strip_phase_moving_frame.py` (read, not run);
- `research/voevodsky/the-cyclic-C2-bar-model-carries-a-mobius-channel-bundle.md`.

The ledger requires immutable participant references and same-route comparison. It does not define the terminal OR as the sign product. It also says that the negative response of N does not specify all its other responses.

We use column positions, not an assumed physical space. An operation below is a permutation of these positions. Algebraic composition records a relation between permutations; it does not impose an execution order on the native relational carrier.

Let the non-N supports be

    S1={1,2}, S2={1,3}.

The literal row exchange that fixes positions 1 and 4 is b=(23).

**Extra assumption C:** admit one permutation y which sends each Si to its complement, simultaneously.

The membership signatures of positions 1,2,3,4 in (S1,S2) are (1,1),(1,0),(0,1),(0,0). Condition C sends each signature to its bitwise complement. Thus it uniquely forces

    y=(14)(23).

Set a=yb=(14). The generated group is G={1,a,b,ab}, isomorphic to C2×C2.

This proves uniqueness GIVEN C. It does not prove that the bare rows require C. The model with only identity and b retains the literal row comparison without C.

## 2. The joint reading is exact and cannot be recovered from marginals

For the column permutation representation, define contrasts

    u=e1−e4, v=e2−e3.

For g=a^x b^y, with x,y in F2,

    g u=(-1)^x u,  g v=(-1)^y v.

Write A(g)=(-1)^x and B(g)=(-1)^y. The retained same-route comparison is

    P(g)=A(g)B(g)=(-1)^(x+y).

The functions 1,A,B,P are the four characters of G. Their mutual orthogonality proves that P is not a linear combination of 1,A,B.

There is also a direct loss example. As column operators,

    I+ab=a+b.

The two route multisets {1,ab} and {a,b} have identical operator sums. But their joint sums are +2 and −2. Hence NO function of the operator sum alone, linear or nonlinear, can recover this joint sum for all route multisets.

For arbitrary real route weights n_g, set

    m=sum n_g, X=sum n_g A(g), Y=sum n_g B(g), Z=sum n_g P(g).

Then every individual weight is recovered by

    n_g = [m+A(g)X+B(g)Y+P(g)Z]/4.

Proof: substitute the four sums. The coefficient of n_h is

    [1+A(g)A(h)][1+B(g)B(h)]/4,

which is 1 for h=g and 0 otherwise.

The column representation consists of two fixed pair-sum lines and the contrast lines u,v. Its operator sum retains exactly m,X,Y, and loses Z. Thus the four-character reconstruction extends the stored fixed-size comparison to arbitrary route weights. It does not depend on the stored count of 35 multisets.

### Dimension scope

The linear observation rank increases from three to four when Z is retained. With m fixed, the affine parameter count increases from two to three. These are two descriptions of the SAME information loss, not competing physical dimension claims.

This is a necessary extra coordinate for complete reconstruction in this model. It is not proof that all native relational questions require complete reconstruction, nor proof that P is the source's final computed OR.

## 3. Frame exchange: symmetric product and oriented area differ

**Extra assumption F:** admit a frame exchange that sends u to v and v to u. One column realization is s=(12)(34). Then

    sas=b, sbs=a.

Together with G this gives D8. The group G by itself satisfies all prior permutation laws without s. Therefore C and the literal row exchange do not force F within this declared model.

On the contrast plane span(u,v), use matrices

    a=[[-1,0],[0,1]], b=[[1,0],[0,-1]], s=[[0,1],[1,0]].

Let q=as. Then

    q=[[0,-1],[1,0]], q²=ab=−I, q⁴=I.

Now distinguish two lines:

- L_sym=span(u odot v), in the symmetric square; this models the product of the two signs;
- L_alt=span(u wedge v), in the exterior square; this models oriented area.

Their actions are:

| Operation | L_sym sign | L_alt sign = determinant on span(u,v) |
|---|---:|---:|
| a | −1 | −1 |
| b | −1 | −1 |
| ab | +1 | +1 |
| s | +1 | −1 |
| q=as | −1 | +1 |
| J=−s | +1 | −1 |

Proof: substitute the images of u and v. Symmetric multiplication commutes; the exterior product changes sign when its factors exchange.

Consequently, extending the G joint character to D8 requires care. The symmetric and exterior lines agree on G but differ on s. For g=a^x b^y s^f their signs are respectively

    eta_sym(g)=(-1)^(x+y),
    eta_alt(g)=(-1)^(x+y+f).

Both are characters because swapping x and y preserves their sum. These are the two real one-dimensional extensions of the joint character: s²=1 allows s to act by either sign.

If the retained reading is the symmetric product, its exchange sign is +1. If the reading is an oriented wedge, its exchange sign is −1. The two readings must not be identified merely because they agree on the original Klein-four routes.

This also distinguishes the prior signed-channel matrix J=−s. Its sum eigenline changes sign, its difference eigenline is fixed, but its symmetric product line does not change sign.

## 4. A quarter-turn CAN give a Möbius quadratic line, conditionally

Suppose a specified base circle has contrast-plane monodromy q. Then q acts by −1 on L_sym. The associated line is

    (R × L_sym)/((t+1,z) ~ (t,−z)),

which is the Möbius line bundle.

Meanwhile det(q)=+1, so the contrast-plane bundle is orientable. There is no contradiction: the Möbius line is in the symmetric square of the plane bundle, not an invariant real line in the plane itself. The plane quarter-turn has no invariant real line.

This is an exact conditional bridge:

    quarter-turn on the two contrast channels
        ⇒ sign reversal on their symmetric product
        ⇒ Möbius quadratic line IF that quarter-turn is the monodromy of a base circuit.

It differs from the prior theorem for J, where a Möbius eigenline lies directly in the rank-two channel bundle.

The BRNN strip's order-four operation is not automatically this particular q. Its sixteen states, contrasts, marks, and phase-dependent coordinate changes must first be related by an explicit transport map.

## 5. A closed walk of fully retained routes does not supply that circuit

There is a precise obstruction to obtaining Möbius holonomy by closing an ordinary walk in the four labeled routes.

Let each vertex g retain its globally defined value P(g). If an edge g→h has the comparison sign

    w(g,h)=P(h)/P(g),

then on every closed walk g0→g1→...→gk=g0,

    product w(gi,gi+1)=P(gk)/P(g0)=+1.

The edge signs form a coboundary. Thus this retained-value comparison alone has trivial closed-walk holonomy.

The same statement holds on fully framed D8 states if the global value eta_sym(g) is retained. It does not rule out a Möbius bundle on a different base: a loop there may lift to a path with different retained endpoints.

For example, take the affine D8 action on route coordinates (x,y). The selected q=a s acts by

    (x,y) ↦ (1+y,x).

Its orbit is (0,0)→(1,0)→(1,1)→(0,1)→(0,0). Each step reverses P; the four-step return preserves it. If a quotient identifies those four route presentations and treats one step as one base circuit, that base can carry the sign-reversing line. But that quotient and its mark transport are additional data. They must be justified, not imposed by dropping the retained route reference.

In particular, calling a single step a 'return to the same carrier' is not enough. One must state which data are the base, which remain in the fiber, and how the endpoint comparison acts on those retained data.

## 6. Result and next obligation

| Direction | Result | Remaining premise |
|---|---|---|
| Joint BRNN comparison | Exact reconstruction requires the extra joint coordinate in the declared four-route model. | Derive admission of the simultaneous complement, and the role of this coordinate in native responses. |
| Frame transport | D8 has two extensions of the joint character; symmetric and exterior readings distinguish them. | Derive the actual exchange and identify the transported reading. |
| Möbius return | A quarter-turn gives a Möbius symmetric-product line over a supplied base circuit. Fully retained route comparisons have trivial closed-walk holonomy. | Derive the base circuit and endpoint identification without losing references. |

## Unanswered:

Construct an internal comparison carrier with:

1. the actual retained source marks;
2. the authorized transport between presentations;
3. a source-defined closed base circuit;
4. an explicit action of its return on the joint line.

The decisive equation is whether that action is +1 or −1. No source-derived value for that return is claimed here. No spatial-dimension theorem or attaining Ramsey capacity law follows yet.
