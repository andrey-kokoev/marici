{-# OPTIONS --cubical --safe #-}
module BaseEdgePlacement where

open import Agda.Builtin.Equality
open import ConeBirthHistory using (Two; old; fresh)

data Empty : Set where

-- A placement over A sends the retained vertex to A by construction.
-- Distinctness is required only for the fresh vertex.
module Over (Point : Set) (A : Point) where
  record Endpoint : Set where
    constructor end
    field B : Point
          distinct : B ≡ A → Empty
  open Endpoint

  place : Endpoint → Two → Point
  place e (old fresh) = A
  place e (old (old ()))
  place e fresh = B e

  recover : (p : Two → Point) → (p fresh ≡ A → Empty) → Endpoint
  recover p apart = end (p fresh) apart

  endpoint-round : (e : Endpoint) → recover (place e) (distinct e) ≡ e
  endpoint-round e = refl

  placement-round : (p : Two → Point) (root : p (old fresh) ≡ A)
                  → (apart : p fresh ≡ A → Empty) (i : Two)
                  → place (recover p apart) i ≡ p i
  placement-round p refl apart (old fresh) = refl
  placement-round p root apart (old (old ()))
  placement-round p root apart fresh = refl
