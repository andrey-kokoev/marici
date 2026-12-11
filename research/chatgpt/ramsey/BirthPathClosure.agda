{-# OPTIONS --cubical --safe #-}
module BirthPathClosure where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.Sigma
open import PairSeedReplay using (hub)
import PairForwardSeed as P
import BirthPathRepair as B

-- Boundary left by inherited pair constraints. h joins the lift hub to
-- the guest center, s joins the two guest spokes. All other links fixed.
spokes : P.End → P.End → Bool → Bool
spokes i j s with P.same i j
... | true = false
... | false = s
edge : Bool → Bool → B.Site → B.Site → Bool
edge h s (B.keep hub) (B.add P.hub) = h
edge h s (B.add P.hub) (B.keep hub) = h
edge h s (B.add (P.arm i)) (B.add (P.arm j)) = spokes i j s
edge h s x y = B.edge x y

-- Only use two distinct-role tetrahedra. No count or traversal of sites.
module _ (h s : Bool) where
  e = edge h s
  Mono : Bool → B.Site → B.Site → B.Site → B.Site → Bool
  Mono k x y z w = P.and (hit x y) (P.and (hit x z) (P.and (hit x w) (P.and (hit y z) (P.and (hit y w) (hit z w))))) where
    hit = λ (a b : B.Site) → P.iff k (e a b)
  H = B.keep hub
  C = B.add P.hub
  wing spoke : P.End → B.Site
  wing = λ i → B.add (P.old i)
  spoke = λ i → B.add (P.arm i)
  BlueClear = Mono false H C (wing P.left) (wing P.right) ≡ false
  RedClear = Mono true H C (spoke P.left) (spoke P.right) ≡ false

forced : ∀ h s → BlueClear h s → RedClear h s → Σ (h ≡ true) (λ _ → s ≡ false)
forced false s () _
forced true true _ ()
forced true false _ _ = refl , refl
