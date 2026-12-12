# Local candidate: split an observed segment

Freeze the following rule for an already marked, ordered polyline. Its domain is a distinct list with a first site and with complete, symmetric observations on consecutive sites. This is a partial local law, not an executor from the empty state. No boundary points are added to the traversal. No grid index or budget is an input.

Read each consecutive directed segment once in the parent. The supplied axis picks the active evidence (east: `yes`, north: `no`) and the sign of a quarter turn (east: positive). An inactive segment is retained. An active segment authorizes one insertion: turn its left endpoint about its midpoint with the right endpoint. Insert the result between the two endpoints. The incoming segment to the inserted point carries the old active evidence; the outgoing segment carries its complement. This encodes a directed bend, not a target support. The endpoint and mark are retained. Repeated old queries must not change. A collision is a defect, not a signal to change construction.

Descent reads the child's adjacent pair observations in order. An active segment starts a two-segment block. Remove its internal site and give the retained segment the active evidence. An inactive segment stands alone. The two blocks have different first colors; no shape test, index, stored parent or list of birth flags is needed. A list of (color, endpoint) steps in a proof denotes this scan, not a new state field.

No rule for observations between a new point and a nonincident site is assumed. If those writes are needed, or if this site law cannot provide the required support, do not implement a fallback or a full executor. Check the scanner separately from its use on an actual observed state.
