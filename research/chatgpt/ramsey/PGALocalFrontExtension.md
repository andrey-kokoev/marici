# Candidate: extension along a frame direction

Fix this law before implementing it. Its source is extrusion of a finite point set by one directed translation. This is not gap refinement. The axis selects a single rigid motion, not a construction or a budget. The state has no history field.

Use the frame origin as a permanent virtual site, never as a stored entry. The frame tip gives the east displacement. Its handed quarter turn about the origin gives the north displacement. Implement translation by two half turns: first about the origin, then about the midpoint of origin and axis tip. A half turn consists of two positive quarter turns. The only geometric operations are `turn`, `midpoint`, `same`, and `parallel`.

Forward: scan the virtual origin and then the stored list in order. For each scanned point, translate it once along the selected axis. An absent image authorizes appending that image. Test absence in the input support, not in an incrementally grown support. The translation is one-to-one on finite affine points, so distinct scanned sites do not compete to emit the same image. Keep the mark and the old list order.

Reverse: scan only the child's stored entries. Keep an entry if and only if its translate along the supplied axis is present in the child support (including the virtual origin). This removes the leading face, not an assumed number of entries. Forward and reverse use the same translation and membership predicate. The required proof on reached states is that every old site has its successor in the child and no newly emitted image has a successor there. The second assertion is not assumed for states with holes.

Observation rule: two distinct stored points get `yes` if the segment between them is parallel to either frame direction, and `no` otherwise. Other queries get `missing`. This tests membership in one of the two line families used by the extrusion; it does not read a destination. Use the same rule after deletion. Its domain is the canonical observation function for the stored support, which includes `blank` on empty support.

Keep the path executor and the audit out of the move definition. Check the step inverse, successive tours, and peak separately. Do not alter this candidate if a check fails.
