{-# OPTIONS --safe --cubical #-}
module PGABoundaryPullback where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Equality

-- The metric PGA operation is reflection in the join of two distinct sites.
-- A boundary is supplied in cyclic order starting with the directed mark.
-- Neither an order finder nor a relation on the new sites is assumed here.
module Boundary {Point Line : Set} (join : Point → Point → Line)
                (mirror : Line → Point → Point) where
  or : Bool → Bool → Bool
  or true _ = true
  or false b = b

  images : (Point → Bool) → Point → List Point → Point → Bool
  images s last [] z = false
  images s last (b ∷ bs) z = or (s (mirror (join last b) z)) (images s b bs z)

  -- Skip the marked side p--q; include the closing side back to p.
  snoc : List Point → Point → List Point
  snoc [] p = p ∷ []
  snoc (x ∷ xs) p = x ∷ snoc xs p

  grow : (Point → Bool) → Point → Point → List Point → Point → Bool
  grow s p q rest z = or (s z) (images s q (snoc rest p) z)

  -- For involutive mirrors the membership pullback is the forward image.
  -- Use geometric equality, not equality of homogeneous representatives.
  source-image : ∀ (_≈_ : Point → Point → Set) (s : Point → Bool) →
                 (∀ x y → x ≈ y → s x ≡ s y) → ∀ l z →
                 mirror l (mirror l z) ≈ z → s (mirror l (mirror l z)) ≡ s z
  source-image _ s respects l z invol = respects _ z invol
