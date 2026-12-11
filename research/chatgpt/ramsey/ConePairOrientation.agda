{-# OPTIONS --cubical --safe #-}
module ConePairOrientation where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
import PairForwardSeed as P
open P using (Pos; p0; p1; p2; p3; p4; all)

data Void : Set where
not : Bool → Bool
not true = false
not false = true
Mixed : Bool → Bool → Bool → Set
Mixed x y z = (x ≡ y) → (y ≡ z) → Void
force : (c s : Bool) → Mixed c s s → s ≡ not c
force true true m with m refl refl
... | ()
force true false m = refl
force false true m = refl
force false false m with m refl refl
... | ()

-- For ANY invariant signing let c be the sign on the swapped pair.
-- x,y,z are signs from either twin to the three fixed vertices.
-- d,e,f are signs within that fixed triple. No full graph enumeration.
noInvariant : (c x y z d e f : Bool) → Mixed c x x → Mixed c y y → Mixed c z z
  → Mixed d x y → Mixed e y z → Mixed f z x → Mixed d e f → Void
noInvariant c x y z d e f mx my mz md me mf last
  rewrite force c x mx | force c y my | force c z mz
        = finish c d e f md me mf last
  where
  finish : ∀ c d e f → Mixed d (not c) (not c) → Mixed e (not c) (not c) → Mixed f (not c) (not c) → Mixed d e f → Void
  finish true true true true _ _ _ m = m refl refl
  finish true false e f m _ _ _ = m refl refl
  finish true true false f _ m _ _ = m refl refl
  finish true true true false _ _ m _ = m refl refl
  finish false false false false _ _ _ m = m refl refl
  finish false true e f m _ _ _ = m refl refl
  finish false false true f _ m _ _ = m refl refl
  finish false false false true _ _ m _ = m refl refl

-- Slot p1 or p2 is tagged, relative to any presentation of the pair.
swap : Pos → Pos
swap p1 = p2
swap p2 = p1
swap i = i
role : Bool → Pos → Pos
role false i = i
role true i = swap i
sign : Bool → Pos → Pos → Bool
sign b i j = P.edge (P.at (role b i)) (P.at (role b j))
legal : (b : Bool) → all (λ i → all λ j → all λ k → P.tripleOK (role b i) (role b j) (role b k)) ≡ true
legal false = refl
legal true = refl
-- Re-presenting the unordered pair swaps the bit and both arguments.
covariant : (b : Bool) → all (λ i → all λ j → P.iff (sign b i j) (sign (not b) (swap i) (swap j))) ≡ true
covariant false = refl
covariant true = refl
