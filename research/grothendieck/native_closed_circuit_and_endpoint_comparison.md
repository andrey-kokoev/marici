# Native closed circuit and endpoint comparison

## Question:

Derive a closed base circuit and its endpoint comparison from the native relations, without an external alignment or a quotient that discards references.

## Answer:

The native table operations supply a closed presentation circuit with an explicit endpoint comparison. It preserves the original occurrence and both endpoints. Thus its induced transport on retained scalar marks has positive return. A separate closed occurrence path exists, but its action on a channel is not specified by endpoint incidence.

These are different constructions. Neither supplies a negative BRNN joint return without further source data.

## 1. The exact native circuit

Source: `research/nima/agda/TableFibrationCycle.agda`, definitions `group-from`, `unpack-reversed`, `twice`, `four`, and `four-correct`.

Let a table Q have occurrences E, labels l:E→L, and endpoint maps s:E→S, t:E→T.

Grouping at the source constructs the dependent family

    F_s(b) = sum over e:E of [s(e)=b].

Its total contains the full occurrence e and its endpoint witness. It does not merge occurrences which share an endpoint.

The declared reversed unpacking uses the same total, but exchanges the endpoint roles:

    D(Q) = unpack-reversed(group-from(Q)).

An occurrence of D(Q) is (b,e,p), where p:s(e)=b. Its fields are

    label = l(e), source = t(e), target = b.

The native presentation circuit is therefore

    Q
      → group-from(Q)
      → D(Q)
      → group-from(D(Q))
      → D(D(Q)).

Each arrow denotes a declared change of presentation. It is not a claim about execution order in the underlying relational carrier. The reversed wiring is explicitly defined in the source; grouping alone does not choose it.

The endpoint comparison closes this circuit:

    kappa_Q : D(D(Q)) ≅ Q.

### Explicit endpoint map

An occurrence of D(D(Q)) has the form

    (c, (b,e,p), q),
    p:s(e)=b,
    q:t(e)=c.

Its label is l(e), its source is b, and its target is c. Define

    kappa_Q(c,(b,e,p),q) = e.

The inverse is

    iota_Q(e) = (t(e), (s(e),e,refl), refl).

Then kappa_Q(iota_Q(e))=e. In the other direction, p and q give the required path from the canonical endpoint witnesses to the supplied ones. This is exactly the dependent-fiber contraction used by `unpack-fibers` and composed by `four-correct`.

The endpoint comparison preserves

    label: l(e)=l(e),
    source: s(e)=b, witnessed by p,
    target: t(e)=c, witnessed by q.

No arbitrary matching is selected. The endpoint map extracts the SAME retained occurrence. The witness coordinates are recovered up to their dependent paths, not simply discarded.

### Binding to the actual seed

`research/nima/agda/ActualSeedEndpointTable.agda` declares the six occurrences

    AB, BC, CA, AD, DB, BA

and contains

    four-recovery : T.TableIso (T.four seed) seed
    four-recovery = T.four-correct seed.

In this table the label of an occurrence is the occurrence itself. Thus the endpoint comparison fixes all six occurrence labels.

In particular, the two-step reversed presentation of AB still has label AB. It is NOT the independent source occurrence BA. The source explicitly proves this in `reversed-AB-label`.

## 2. Return of retained marks along this circuit

Let m:E→M be any retained mark. Extend it to the presentations by reading the retained occurrence:

    m_D(b,e,p)=m(e),
    m_DD(c,(b,e,p),q)=m(e).

Therefore

    m_DD = m composed with kappa_Q.

Under the endpoint comparison, m returns to itself. For two retained sign readings A and B on E, their same-occurrence product also returns unchanged:

    P(e)=A(e)B(e),
    P_DD(c,(b,e,p),q)=P(e).

This gives positive return for the line whose transport is defined by these inherited marks. It does not calculate the holonomy of an independently supplied channel bundle.

A sign reversal would require an additional action on a mark fiber, rather than the inherited action above. A label-preserving table equivalence does not prohibit every such extra action; it simply does not specify one.

**Base-circle scope:** the source supplies this finite circuit of presentations and its closing equivalence. It does not by that fact provide the cyclic structure, circle action, or signed channel representation used in the earlier Möbius theorem. Realizing its indexing loop as a circle would still give positive return for the inherited marks just computed.

## 3. The smaller literal BRNN circuit

The column correspondence used in the literal audit fixes columns 1 and 4 and exchanges columns 2 and 3:

    b=(23).

It gives the two-presentation circuit

    BRNN --b--> BNRN --b--> BRNN,
    b²=identity.

This circuit does not require the extra simultaneous support-complement operation. It is a closed comparison in the stated column model, not an identification of all four Klein-four routes.

For u=e1−e4 and v=e2−e3,

    b(u)=u, b(v)=−v.

Hence the symmetric product changes sign on each leg:

    u odot v ↦ −u odot v ↦ u odot v.

The endpoint comparison on the original columns is identity. The full return sign is +1. Treating the first leg alone as a closed circuit would require a further identification of the two presentations. The literal row correspondence does not supply that identification as a mark-preserving return.

The generic table theorem can apply to an explicitly encoded BRNN relation table. The six-arrow seed table is not silently identified with that BRNN table; no such bridge is proved here.

## 4. A different native circuit: AB followed by BA

The occurrence endpoints themselves give

    z = AB · BA : A→A.

Endpoint closure is literal: target(BA)=source(AB)=A. No quotient or external alignment is needed to form this closed path.

But endpoint closure does not mean that z is the identity history, or that it acts by identity on a payload.

Source: `research/nima/agda/SeedFirstReturnActions.agda`.

- `append` constructs composition of retained histories.
- `r00` is this two-occurrence return.
- `History A` retains the entire word.
- `Effects` explicitly takes the payload types X and each occurrence action `act` as PARAMETERS.

The canonical action on retained histories is

    h ↦ append h z.

It is not the identity: it adds two occurrences to the word. In particular, the empty history and z have different lengths. This history operation is not a signed line transport.

If a payload interpretation is provided, the returned payload is

    act(BA)(act(AB)(x)).

The incidence table does not determine this composite.

### Exact underdetermination test, without a search

Take the same two-element fiber {+1,−1} at every vertex. Two assignments satisfy the same occurrence endpoints and free path composition:

1. Assign identity to every occurrence. Then the action of z is +1.
2. Assign sign reversal to BA and identity to every other occurrence. Then the action of z is −1.

Both retain the full path separately, as the source `Effects` module requires. All edge actions are bijections. Thus endpoint incidence, composition, and reversibility alone cannot choose the return sign.

This is an independence argument for the endpoint-and-free-path fragment read here. It is not a claim that both assignments satisfy additional, unexamined native response rules or reflection constraints. Neither assignment is proposed as the intended BRNN interpretation.

## 5. Why the native comparison constructors do not fill the gap

Source: `research/nima/agda/NativeTableRules.agda`.

A comparison requires the data

    e : Ty(a) ≃ Ty(b),
    p : e(value(a)) = value(b).

These are arguments of `comparison-package`. They are not inferred from a shared endpoint name. `compose-comparisons` composes supplied comparisons and retains them. `higher-package` similarly requires the higher equality as an argument.

For a proposed endpoint action q, the use of these constructors must therefore provide both the actual equivalence and its marked-value comparison. Naming q a quarter-turn does not provide those terms.

The table circuit DOES supply these structural recovery witnesses for its own table data through `four-correct`. It does not supply a negative action on a separately introduced joint-sign line.

## 6. Derived result

| Carrier | Closed circuit | Endpoint comparison | Joint-sign conclusion |
|---|---|---|---|
| Native table presentations | Two group/reversed-unpack pairs | Extract the retained occurrence; preserve label and endpoints | +1 for inherited marks |
| Literal BRNN column comparison | b followed by b | Identity on all four columns | +1 on the symmetric product |
| Actual six-arrow incidence | AB followed by BA | Same base vertex A; retained word is nonempty | Payload sign is not determined |

Thus a closed circuit can be derived internally. What cannot be derived from these rules is the desired NEGATIVE endpoint comparison on the BRNN joint line.

## Verification scope

This note reads existing Agda declarations and gives their explicit mathematical maps. No Agda build, Rzk check, graph generator, or finite search was run. The existence of a declaration in the source is not reported as a fresh type-check result.

## Unanswered:

Which native relation supplies a mark-fiber action that is not merely recovery of the retained occurrence? To obtain the proposed Möbius result, that action must be bound to a specific closed base circuit and must reverse the actual joint line.

The immediate missing item is not another chosen quotient or numerical dimension count. It is the source term for that fiber transport, with its marked-value comparison.
