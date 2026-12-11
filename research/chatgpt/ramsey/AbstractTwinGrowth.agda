{-# OPTIONS --cubical --safe #-}
module AbstractTwinGrowth where

open import AbstractConeExtension
open Both

data Color : Set where red blue : Color
-- Copy the pivot row except at the pivot, where we install the tie color.
-- No decidable equality on the carrier: the pivot is marked by a sum.
module Grow {X : Set} (sign : Add X → Add X → Color) (tie : Color) where
  link : Add X → Color
  link apex = tie
  link (old x) = sign apex (old x)
  result : Add (Add X) → Add (Add X) → Color
  result (old x) (old y) = sign x y
  result apex (old y) = link y
  result (old x) apex = link x
  result apex apex = tie -- diagonal ignored

-- Generic safety for the two cases. R is the loopless old edge relation
-- for one color, L the proposed new neighbors of that color.
module Check {X : Set} (p : X) (R : X → X → Set) (L : X → Set) where
  open Insert R L
  All : X → Set
  All _ = Unit
  -- At the non-tie color every new neighbor was already a pivot neighbor.
  unchanged : ∀ s → (∀ x → L x → R p x) → Not (Clique (step s) All R)
            → Not (Clique (step s) (λ _ → Unit) Edge)
  unchanged s sub forbid = safe s forbid (λ k → forbid (pick p (both unit
    (mapP s (λ x l → both unit (sub x l)) k))))
  -- At the tie color the forbidden shape grows by at most one position.
  raised : ∀ s → Not (Clique s All R) → Not (Clique (step s) (λ _ → Unit) Edge)
  raised s forbid = safe s (λ { (pick x (both _ k)) → forbid (mapP s (λ y _ → unit) k) })
                           (λ k → forbid (mapP s (λ y _ → unit) k))

-- Define the actual loopless link in the opposite color by cases.
-- The proof at the pivot is empty, not an equality test on vertices.
module Twin {X : Set} (R : Add X → Add X → Set) where
  otherLink : Add X → Set
  otherLink apex = Void
  otherLink (old x) = R apex (old x)
  subset : ∀ x → otherLink x → R apex x
  subset apex ()
  subset (old x) l = l
  preserves = Check.unchanged apex R otherLink
  nonTieSafe : ∀ s → Not (Clique (step s) (λ _ → Unit) R) →
    Not (Clique (step s) (λ _ → Unit) (Insert.Edge R otherLink))
  nonTieSafe s = preserves s subset
  tieLink : Add X → Set
  tieLink apex = Unit
  tieLink (old x) = R apex (old x)
  tieSafe = Check.raised apex R tieLink
