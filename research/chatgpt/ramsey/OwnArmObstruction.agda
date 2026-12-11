{-# OPTIONS --cubical --safe #-}
module OwnArmObstruction where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
import PairForwardSeed as P
open import PairSeedReplay using (Lift; old; arm; Void)

_≠_ : ∀ {X : Set} → X → X → Set
x ≠ y = x ≡ y → Void
record Edge {X : Set} (g : X → X → Bool) (k : Bool) (x y : X) : Set where
  constructor edge
  field distinct : x ≠ y
        colored : g x y ≡ k
Free : ∀ {X} → (X → X → Bool) → Bool → Set
Free g k = ∀ a b c d → Edge g k a b → Edge g k a c → Edge g k a d → Edge g k b c → Edge g k b d → Edge g k c d → Void

-- No prescription at the hub or between arms. Only the non-owner
-- cross-links are fixed. A disjoint old blue edge forces an arm edge red.
module Force {X : Set} (g : Lift X → Lift X → Bool)
  (off : ∀ i j → i ≠ j → g (old i) (arm j) ≡ false) (safe : Free g false) where
  cross : ∀ i j → i ≠ j → Edge g false (old i) (arm j)
  cross i j h = edge (λ ()) (off i j h)
  forced : ∀ x y i j → x ≠ y → i ≠ j → x ≠ i → x ≠ j → y ≠ i → y ≠ j →
    g (old x) (old y) ≡ false → Edge g true (arm i) (arm j)
  forced x y i j xy ij xi xj yi yj oldBlue = edge armDiff (decide _ refl) where
    strip : (z : X) → Lift X → X
    strip z (arm w) = w
    strip z _ = z
    ap : ∀ {T U : Set} (f : T → U) {a b} → a ≡ b → f a ≡ f b
    ap f refl = refl
    armDiff : arm i ≠ arm j
    armDiff h = ij (ap (strip i) h)
    oldDiff : old x ≠ old y
    oldDiff h = xy (ap un h) where
      un : Lift X → X
      un (old z) = z
      un _ = x
    decide : ∀ k → g (arm i) (arm j) ≡ k → g (arm i) (arm j) ≡ true
    decide true e = e
    decide false e with safe (old x) (old y) (arm i) (arm j) (edge oldDiff oldBlue)
                           (cross x i xi) (cross x j xj) (cross y i yi) (cross y j yj) (edge armDiff e)
    ... | ()

-- Positions in the generated walk (not numerical coordinates).
open P using (p0; p1; p2; p3; p4)
module Seed (g : Lift P.Pos → Lift P.Pos → Bool)
  (keep : ∀ i j → g (old i) (old j) ≡ P.edge (P.at i) (P.at j))
  (off : ∀ i j → i ≠ j → g (old i) (arm j) ≡ false) where
  impossible : Free g false → Free g true → Void
  impossible noBlue noRed = noRed (arm p0) (arm p1) (arm p2) (arm p3)
    (force p2 p4 p0 p1 (λ ()) (λ ()) (λ ()) (λ ()) (λ ()) (λ ()) (keep p2 p4))
    (force p1 p3 p0 p2 (λ ()) (λ ()) (λ ()) (λ ()) (λ ()) (λ ()) (keep p1 p3))
    (force p1 p4 p0 p3 (λ ()) (λ ()) (λ ()) (λ ()) (λ ()) (λ ()) (keep p1 p4))
    (force p0 p3 p1 p2 (λ ()) (λ ()) (λ ()) (λ ()) (λ ()) (λ ()) (keep p0 p3))
    (force p0 p2 p1 p3 (λ ()) (λ ()) (λ ()) (λ ()) (λ ()) (λ ()) (keep p0 p2))
    (force p1 p4 p2 p3 (λ ()) (λ ()) (λ ()) (λ ()) (λ ()) (λ ()) (keep p1 p4)) where
    force = Force.forced g off noBlue
