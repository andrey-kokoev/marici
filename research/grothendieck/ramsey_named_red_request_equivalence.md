# Exact equivalence for further named red requests in one row

Fix a legal (3,k) parent. A complete red support is independent in the red graph and hits every old blue (k-1)-set. A request P requires P to be red and leaves all other contacts open. Let L(P) denote existence of a complete support containing P; let U(P) consist of members v with L(P union {v}).

**Lemma.** Two requests have identical answers to all further red requests X (including empty X) iff their signatures (L(P), U(P)) agree.

**Proof.** Necessity uses empty and singleton tests. For sufficiency, a completion containing P union X can be enlarged to a maximal red-independent set M without losing any hit. Every m in M belongs to U(P). If U(P)=U(Q), each m can coexist with every required member of Q, since it has a legal completion together with Q. Thus no red edge joins Q to M. Maximality implies Q is contained in M, so M completes Q union X too. Reverse the roles of P and Q. Dead requests all reject every continuation. The signature is minimal as an equivalence relation for this query, not necessarily as a bit encoding. Forcing blue values, counting completions and attaching a subsequent vertex are different tasks.

[Exhaustive (3,4) checker](checkers/ramsey34_contact_continuations.py)
