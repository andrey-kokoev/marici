# Replay of the archived partner test on the live 62-pair peak

The relevant prior deductions are `step` in `check_witness_partner_counts.py` and `derive` in `check_common_neighbor_bounds.py`. For this replay the input is `trace(seed)` from `check_mark_view_trace.py` plus one pass of `check_common_capacity.step`, not the older scripts' main-program inputs. Call the old functions on the sorted live sites with `pair` the canonical unordered edge. Their deductions need no solver, group enumeration, residue chart, or complete graph. The older scripts also have separate controls; those are not part of this replay.

* The bounds pass alone adds nothing. The partner pass with `triangle_support=False` adds nothing.
* Setting `triangle_support=True` adds just the positive pair between (-1,2) and (2,1).
* Starting from those 63 entries, the old bounds pass reports successive totals 67, 73, 79, 106, 136 (sorted-site traversal). Its rules include degree eight, the 3/4 common-neighbor bounds, exclusion of simultaneous witnesses after saturation, and exclusion of a uniform four.
* All 2,380 four-site subsets of the resulting relation were checked. None was uniform. On the two reverse-only pairs in forward coordinates the results are negative for (0,2)--(1,3) and positive for (-1,2)--(1,3).

## Why the extra pair follows

The pair from (-1,2) to the root (0,0) is negative. Its three common negative neighbors must be mutually positive, or a negative pair among them would form a uniform four with the endpoints. Suppose (2,1) were one of the three. Among sites not already excluded by the endpoint observations, only (3,1) and (2,3) can be its two positive partners. But the observation between these two is negative. Thus (2,1) is not a common negative neighbor. Its observation at the root is negative, so its relation to (-1,2) must be positive.

This is a local proof that a candidate cannot have the necessary partners. It is stronger than counting the candidates. The full replay is a diagnostic, not an Agda proof of the capacity theorem or a new move in the journey.
