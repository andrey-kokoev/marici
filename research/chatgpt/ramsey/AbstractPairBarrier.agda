{-# OPTIONS --cubical --safe #-}
module AbstractPairBarrier where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality

data Empty : Set where
_≠_ : ∀ {A : Set} → A → A → Set
x ≠ y = x ≡ y → Empty

-- No finiteness or enumeration assumed. Fresh sites are disjoint from X.
module Barrier {X G : Set} (base : X → X → Bool) (row : G → X → Bool) where
  record Block (a b : G) (k : Bool) : Set where
    field
      x y : X
      distinct : x ≠ y
      xy : base x y ≡ k
      ax : row a x ≡ k
      ay : row a y ≡ k
      bx : row b x ≡ k
      by : row b y ≡ k

  -- A selected pair with inherited witnesses for *either* link color.
  record BarrierPair : Set where
    field
      a b : G
      apart : a ≠ b
      locked : (k : Bool) → Block a b k

  -- This is only the two-inherited/two-fresh part of legality. Even
  -- this necessary fragment suffices: no triangle among guests is used.
  ClearPairs : (G → G → Bool) → Set
  ClearPairs link = (a b : G) → a ≠ b → Block a b (link a b) → Empty

  noCompletion : BarrierPair → (link : G → G → Bool) → ClearPairs link → Empty
  noCompletion p link clear = clear a b apart (locked (link a b))
    where open BarrierPair p
