{-# OPTIONS --cubical --safe #-}
module SpokePairTransport where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Nat using (Nat; _+_; _==_)
open import Agda.Builtin.Equality
open import PentagonForwardMark using (Direction; north; east; south; west)
import ConeHistoryEight as H
open import SewnCornerSpoke using (not; _∨_)
open import SeamAnchorRows using (both)
open import SeamRotationFreedom using (same; all; phases)
open import SpokeRowDecoder using (prev; bit; B)

record Arrow : Set where
  constructor arrow
  field start : Direction
        clockwise : Bool
open Arrow
end : Arrow → Direction
end (arrow d true) = H.next d
end (arrow d false) = prev d
blue : Arrow → H.Vertex → Bool
blue a (H.c i) = H.eq (start a) i
blue a (H.s i) = H.eq (start a) i ∨ H.eq (end a) i

-- Count common blue neighbors in the opposite copy only.
count : (H.Vertex → Bool) → List H.Vertex → Nat
count p [] = 0
count p (x ∷ xs) = bit (p x) + count p xs
shared : Arrow → Arrow → Nat
shared a b = count (λ x → both (blue a x) (blue b x)) H.vertices
-- A red pair of source spokes forbids a red edge among common red targets.
noRedEdge : Arrow → Arrow → Bool
noRedEdge a b = all (λ x → all (λ y → not (both (H.red x y) (both (r x) (r y)))) H.vertices) H.vertices where
  r : H.Vertex → Bool
  r = λ x → not (blue a x ∨ blue b x)
opposite : Direction → Direction
opposite i = H.next (H.next i)
oppRule adjRule : Arrow → Arrow → Bool
oppRule a b = not (both (shared a b == 0) (noRedEdge a b)) ∨
              both (H.eq (opposite (start a)) (start b)) (same (clockwise a) (clockwise b))
-- The opposite mark is already occupied. Exclude its reuse here.
adjRule a b = not (both (shared a b == 1) (not (H.eq (opposite (start a)) (start b)))) ∨
              both (H.eq (H.next (start a)) (start b) ∨ H.eq (prev (start a)) (start b)) (same (clockwise a) (clockwise b))
A : (Arrow → Bool) → Bool
A p = all (λ d → B (λ h → p (arrow d h))) phases
oppositeTransport : A (λ a → A (oppRule a)) ≡ true
oppositeTransport = refl
adjacentTransport : A (λ a → A (adjRule a)) ≡ true
adjacentTransport = refl

-- One common blue target alone does not propagate the turn.
ambiguous : both (shared (arrow north true) (arrow south false) == 1)
                 (not (same true false)) ≡ true
ambiguous = refl
