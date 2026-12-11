{-# OPTIONS --cubical --safe #-}
module AbstractTwinSaturation where

open import AbstractConeExtension using (Void; Unit; unit; Add; old; apex)
open import AbstractPivotSubstitution using (Sum; out; inside)
import AbstractLocalSubstitution as L

data Pair : Set where root twin : Pair

Tie : Pair → Pair → Set
Tie root twin = Unit
Tie twin root = Unit
Tie root root = Void
Tie twin twin = Void

-- Work in the prospective tie color. The other color has no internal edge.
module Test {X : Set} (R : Add X → Add X → Set) where
  module T = L.Local R Tie
  NoTetra : ∀ {V : Set} → (V → V → Set) → Set
  NoTetra E = ∀ a b c d → E a b → E a c → E a d → E b c → E b d → E c d → Void
  Clear = ∀ x y → R apex (old x) → R apex (old y) → R (old x) (old y) → Void
  noFace : ∀ {a b c} → Tie a b → Tie a c → Tie b c → Void
  noFace {root} {root} ()
  noFace {twin} {twin} ()
  noFace {root} {twin} {root} _ ()
  noFace {root} {twin} {twin} _ _ ()
  noFace {twin} {root} {twin} _ ()
  noFace {twin} {root} {root} _ _ ()

  -- These two maps are the exact local criterion, not just a sufficient test.
  insert : NoTetra R → Clear → NoTetra T.E
  insert safe clear = T.Proof.safe safe (λ {i j k} → noFace {i} {j} {k}) (λ {i j x y} _ → clear x y)
  necessary : NoTetra T.E → Clear
  necessary safe x y px py xy = safe (inside root) (inside twin) (out x) (out y) unit px py px py xy

  module Opposite (Q : Add X → Add X → Set) where
    blank : Pair → Pair → Set
    blank _ _ = Void
    module O = L.Local Q blank
    always : NoTetra Q → NoTetra O.E
    always safe = O.Proof.safe safe (λ ()) (λ ())
