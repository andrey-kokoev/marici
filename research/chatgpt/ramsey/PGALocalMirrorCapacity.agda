{-# OPTIONS --safe --cubical #-}
module PGALocalMirrorCapacity where

-- Independent of which live hinge is selected, its color, and the chart.
-- No use of this limit is permitted inside the selector.
open import Agda.Builtin.Nat using (Nat; suc; zero; _+_; _==_)
open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import Agda.Builtin.Equality
open import PGAAbstractJourney using (Plane)
import PGALocalObservedHinge as Hinge
import PGAObservedGrid as Audit

infix 4 _≤_
data _≤_ : Nat → Nat → Set where
  z : ∀ {n} → 0 ≤ n
  s : ∀ {i j} → i ≤ j → suc i ≤ suc j
weaken : ∀ {i j} → i ≤ j → i ≤ suc j
weaken z = z
weaken (s p) = s (weaken p)
notNext : ∀ {n m} → n ≤ m → (n == suc m) ≡ false
notNext z = refl
notNext (s p) = notNext p

module Bound (π : Plane) where
  module H = Hinge.Law π
  module W = H.W
  module A = Audit.Test π
  open Plane π using (Point)
  module Row (r h : Point) where
    module S = H.C.Along r h
    images : ∀ old xs → W.length (S.copies old xs) ≤ W.length xs
    images old [] = z
    images old (x ∷ xs) with W.G.has old (S.mir x)
    ... | true = weaken (images old xs)
    ... | false = s (images old xs)
    appendBound : ∀ xs ys {n} → W.length ys ≤ n → W.length (H.C._++_ xs ys) ≤ W.length xs + n
    appendBound [] ys p = p
    appendBound (x ∷ xs) ys p = s (appendBound xs ys p)
    bound : ∀ xs → W.length (H.C._++_ xs (S.copies xs xs)) ≤ W.length xs + W.length xs
    bound xs = appendBound xs _ (images xs xs)
    tooShort : ∀ xs → W.length xs ≡ 8 → (W.length (H.C._++_ xs (S.copies xs xs)) == 17) ≡ false
    tooShort xs l = notNext (as16 (bound xs)) where
      as16 : ∀ {n} → n ≤ W.length xs + W.length xs → n ≤ 16
      as16 rewrite l = λ p → p
  peak : Maybe W.State → Bool
  peak nothing = false
  peak (just t) = A.check Audit.four Audit.four t
  noPeak : ∀ a t → W.length (W.State.sites t) ≡ 8 → peak (H.push a t) ≡ false
  noPeak a (W.state W.bare _ _) l = refl
  noPeak a (W.state (W.arc r _) xs e) l with H.first a e r xs
  ... | nothing = refl
  ... | just h rewrite Row.tooShort r h xs l = refl
