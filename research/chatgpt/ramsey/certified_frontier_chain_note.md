# Boundary closure and local square completion on the marked Ramsey chain

**Result:** Starting from a regular pentagon's signed incidence graph and a directed first-sign edge, the same frontier rule and local writer attain orders 8 and 13. The integrated run recovered the marked starting state twice for each of the ten directed marks. This is a finite construction result, not a new Ramsey threshold.

## Boundary certificate

At target `[3,k]`, first-sign neighbours form a second-sign clique and hence number at most `k−1`. Second-sign neighbours form a legal predecessor, of order at most the previous maximum `m`. This gives the ceiling `1+(k−1)+m`. At equality every first-sign degree is `k−1`; an odd degree sum excludes equality. Starting from the known maximum 5 for `[3,3]`, this excludes order 9 by parity and order 14 by neighbourhood size. Attainment requires a separate construction.

A pole is a new point with no first-sign seed contact. **Terminal necessity** means that changing any new first-sign link to the second sign at closure would violate the bounds. This is a constructor requirement, not a Ramsey axiom. In the lower step, legality alone does not imply that a pole exists.

The checker projects the boundary onto old-to-new link variables. A pair of slots with a common first-sign seed contact cannot meet. A pair missing a common second-sign clique of size `k−2` must meet. The checker also uses degree limits, forbidden cliques of forced links, and possible deletion witnesses for forced new first-sign links. It does not choose unresolved signs between slots. At each ceiling, the projected constraints are satisfiable; adding either “zero empty rows” or “at least two empty rows” is unsatisfiable. Thus there must be exactly one pole in any admissible completion at that ceiling. The forward writer then constructs such a completion.

## Frontier and fill

Start with the ordered path from the reflected tail through the fixed seed point to the marked tail. If a path is not yet in a square, require a new common neighbour of its ends. If it already lies in a unique square, follow the square in that direction. At each directed edge, extend the path along each first-sign link leaving the square. This gives one open path at order 5 and four at order 8. The mark and the centre tag retain the seed frame. No point coordinates are part of the returned carrier.

| Step | Ceiling attained | After direct sign propagation | Remaining work |
|---|---:|---|---|
| `[3,3] → [3,4]` | 8 | Three unresolved links | For each link, propagation from one trial sign gives a contradiction. |
| `[3,4] → [3,5]` | 13 | No unresolved links | None. |

## Reverse test and scope

The inverse tests removal of a pole and its first-sign neighbours. It checks the mark, centre tag, terminal necessity, frontier obligations, and the route back to the seed. An immediate cut need not identify a unique predecessor. The test uses the live state, not a saved predecessor. For each directed mark it ran `5 → 8 → 13 → 8 → 5` twice. At each return it compared every ordered sign, the mark and the centre tag. It also checked the clique bounds of each constructed output. The experiment does not prove a general rule for later targets or a unique PGA position for each new point.

## Reproduction

From `research/chatgpt/ramsey` run:

```sh
uv run --offline --no-project --with python-sat python -B check_certified_frontier_chain.py
```

[Integrated boundary and return check](check_certified_frontier_chain.py) · [local writer](check_frontier_local_writes.py) · [frontier and inverse](check_square_frontier_chain.py) · [ledger entry 4427](../../../src/ledger/20261209-4427%20Boundary%20Closure%20and%20Square%20Completion%20Recover%20a%20Marked%20Ramsey%20Chain.md).
