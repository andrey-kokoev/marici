{-# OPTIONS --cubical --safe #-}
module SpokeAxisClosure where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.Nat using (_+_; _==_)
open import SpokePairTransport
open Arrow
open import SewnCornerSpoke using (not; _∨_)
open import SeamAnchorRows using (both)
open import SeamRotationFreedom using (all; same)
open import SpokeRowDecoder using (bit; B)
import ConeHistoryEight as H

-- Opposite source spokes are red-linked. Their common red targets
-- cannot contain a red edge. This ALONE pins down the opposite row.
back : Arrow → Arrow
back a = arrow (opposite (start a)) (clockwise a)
match : Arrow → Arrow → Bool
match a b = both (H.eq (start a) (start b)) (same (clockwise a) (clockwise b))
axis : A (λ a → A (λ b → not (noRedEdge a b) ∨ both (match (back a) b) (shared a b == 0))) ≡ true
axis = refl

-- For pole and a second corner, the common red targets are its own
-- spoke and precisely those first spokes whose marks miss this corner.
-- Hence the dual common-neighbor quota excludes any duplicate mark.
quota : Bool → Bool → Bool → Bool → Bool
quota a b c d = (1 + bit (not a) + bit (not b) + bit (not c) + bit (not d)) == 4
noReuse : B (λ a → B (λ b → B (λ c → B (λ d → not (quota a b c d) ∨ not (both a b))))) ≡ true
noReuse = refl

-- Adjacent source spokes are blue-linked; their common blue targets
-- cannot contain a blue edge (omit the diagonal).
diff : H.Vertex → H.Vertex → Bool
diff (H.c i) (H.c j) = not (H.eq i j)
diff (H.s i) (H.s j) = not (H.eq i j)
diff _ _ = true
noBlueEdge : Arrow → Arrow → Bool
noBlueEdge a b = all (λ x → all (λ y → not (both (both (diff x y) (not (H.red x y))) (both (u x) (u y)))) H.vertices) H.vertices where
  u : H.Vertex → Bool
  u x = both (blue a x) (blue b x)
-- Compare a marked axis to a transverse row from BOTH ends.
transverse : Arrow → Arrow → Bool
transverse a b = both (not (H.eq (start a) (start b) ∨ H.eq (start (back a)) (start b)))
                      (both (noBlueEdge a b) (noBlueEdge (back a) b))
close : A (λ a → A (λ b → not (transverse a b) ∨
          both (same (clockwise a) (clockwise b)) (both (shared a b == 1) (shared (back a) b == 1)))) ≡ true
close = refl
