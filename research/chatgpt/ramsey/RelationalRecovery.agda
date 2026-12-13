{-# OPTIONS --cubical --safe #-}
module RelationalRecovery where

open import Forecast
open import PathRestrictions using (four; three; a; b; c; d; path)
open import LiveFutures using (patternRow; leftOK; otherPath; liveFuture)
open import PathRestrictions using (legalPath)
open Both

-- Two known disjoint contacts of opposite colors force the cross contacts
-- to alternate. No assumption about the other sites or future plans.
otherEdge : ∀ {n} (g : Graph n) k i j → Not (i ≡ j) → Not (Edge g k i j) → Edge g (opp k) i j
otherEdge empty k ()
otherEdge (add g x) k apex apex ne with ne refl
... | ()
otherEdge (add g x) k apex (old j) ne = opposite k (x j)
otherEdge (add g x) k (old i) apex ne = opposite k (x i)
otherEdge (add g x) k (old i) (old j) ne = otherEdge g k i j (λ e → ne (cong old e))

module Switch {n} (g : Graph n) (legal : Legal three g) where
  turn : ∀ k i j l → Not (i ≡ l) → Edge g k i j → Edge g k j l → Edge g (opp k) i l
  turn k i j l ne e f = otherEdge g k i l ne λ h → legal k
    (pick i (both unit (pick j (both (both unit e)
      (pick l (both (both (both unit h) f) unit))))))

  module Rectangle (u v w z : Site n) (uz : Edge g N u z) (vw : Edge g Y v w)
    (uv : Not (u ≡ v)) (uw : Not (u ≡ w)) (zv : Not (z ≡ v)) (zw : Not (z ≡ w)) where
    data Pattern : Set where
      straight : Edge g Y u v → Edge g N u w → Edge g Y z w → Edge g N z v → Pattern
      crossed : Edge g N u v → Edge g Y u w → Edge g N z w → Edge g Y z v → Pattern

    classify : Pattern
    classify with edgeDec g Y u v
    ... | yes e = straight e f h j where
      f = turn Y u v w uw e vw
      h = turn N z u w zw (symmetric g N u z uz) f
      j = turn Y z w v zv h (symmetric g Y v w vw)
    ... | no e = crossed f j h k where
      f = otherEdge g Y u v uv e
      k = turn N z u v zv (symmetric g N u z uz) f
      h = turn Y z v w zw k vw
      j = turn N u z w uw uz h

-- A single positive test supplies both fixed edges. Both alternatives
-- survive even the complete signed observations of the reference path.
module FromRow (g : Graph four) (ok : Legal three (add g patternRow)) where
  pass : Pass three g patternRow
  pass = necessary {r = three} {g} {patternRow} ok
  outer : Edge g N a d
  outer = otherEdge g Y a d (λ ()) λ e → pass Y
    (pick a (both unit (pick d (both (both unit e) unit))))
  inner : Edge g Y b c
  inner = otherEdge g N b c (λ ()) λ e → pass N
    (pick b (both unit (pick c (both (both unit e) unit))))
  module R = Switch.Rectangle g (restrictLegal {r = three} {g} {patternRow} ok)
    a b c d outer inner (λ ()) (λ ()) (λ ()) (λ ())
  open R public

observed : ∀ g → Future three path g → Legal three (add g patternRow)
observed g eq = fst (eq (step end) (next patternRow done))
  (admit {r = three} {path} {patternRow} legalPath leftOK)

module Left = FromRow path (admit {r = three} {path} {patternRow} legalPath leftOK)
module Right = FromRow otherPath (observed otherPath liveFuture)
first : Left.Pattern
first = Left.straight unit unit unit unit
second : Right.Pattern
second = Right.crossed unit unit unit unit
