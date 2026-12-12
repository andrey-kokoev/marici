{-# OPTIONS --cubical --safe #-}
module SaturationExamples where
open import Saturation
open import PathRestrictions using (three; four; path; row; extendible; a; b; c; d)
open Both

-- The row YNNY closes the Y path into a pentagon.
pentagon : Graph (step four)
pentagon = add path (row Y N N Y)
legalPentagon : Legal three pentagon
legalPentagon = Pick.rest extendible

-- A hit subset of the path exists that contains no N edge.
pathNotBlocked : Not (Criterion.Blocked three path)
pathNotBlocked blocked = snd (Criterion.sufficientBlock three path
  (prefixLegal (step end) three path extendible) blocked) extendible

-- In the pentagon, let e be the last site. If e is outside the hit set,
-- both a and d must be inside. If e is inside, b or c must be inside.
-- Each case exhibits an N edge. Minimality is not needed for this example.
module Five = Criterion three pentagon
blocks : Five.Blocked
blocks x minimal with sameDec N (x apex)
... | no out = pick (old a) (both ha (pick (old d) (both (both hd unit) unit))) where
  ey = opposite N (x apex) out
  ha : same N (x (old a))
  ha = opposite Y (x (old a)) λ ay → fst minimal
    (pick apex (both ey (pick (old a) (both (both ay unit) unit))))
  hd : same N (x (old d))
  hd = opposite Y (x (old d)) λ dy → fst minimal
    (pick apex (both ey (pick (old d) (both (both dy unit) unit))))
... | yes en with sameDec N (x (old b))
...   | yes bn = pick apex (both en (pick (old b) (both (both bn unit) unit)))
...   | no out = pick apex (both en (pick (old c) (both (both cn unit) unit))) where
  by = opposite N (x (old b)) out
  cn : same N (x (old c))
  cn = opposite Y (x (old c)) λ cy → fst minimal
    (pick (old b) (both by (pick (old c) (both (both cy unit) unit))))

pentagonSaturated : Saturated three pentagon
pentagonSaturated = Five.sufficientBlock legalPentagon blocks
