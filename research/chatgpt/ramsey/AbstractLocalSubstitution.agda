{-# OPTIONS --cubical --safe #-}
module AbstractLocalSubstitution where

open import AbstractConeExtension using (Add; apex; old; Void)
open import AbstractPivotSubstitution using (Sum; out; inside)

module Local {X Y : Set} (R : Add X → Add X → Set) (S : Y → Y → Set) where
  E : Sum X Y → Sum X Y → Set
  E (out x) (out y) = R (old x) (old y)
  E (out x) (inside _) = R apex (old x)
  E (inside _) (out x) = R apex (old x)
  E (inside x) (inside y) = S x y

  -- Only the double-pair obstruction sees BOTH the fiber and the pivot link.
  module Proof
    (outside : ∀ a b c d → R a b → R a c → R a d → R b c → R b d → R c d → Void)
    (triangle : ∀ {i j k} → S i j → S i k → S j k → Void)
    (mixed : ∀ {i j x y} → S i j → R apex (old x) → R apex (old y) → R (old x) (old y) → Void) where
    safe : ∀ a b c d → E a b → E a c → E a d → E b c → E b d → E c d → Void
    safe (out a) (out b) (out c) (out d) = outside _ _ _ _
    safe (inside a) (out b) (out c) (out d) = outside apex _ _ _
    safe (out a) (inside b) (out c) (out d) ab ac ad bc bd cd = outside apex _ _ _ ab bc bd ac ad cd
    safe (out a) (out b) (inside c) (out d) ab ac ad bc bd cd = outside apex _ _ _ ac bc cd ab ad bd
    safe (out a) (out b) (out c) (inside d) ab ac ad bc bd cd = outside apex _ _ _ ad bd cd ab ac bc
    safe (inside a) (inside b) (out c) (out d) ab ac ad bc bd cd = mixed ab ac ad cd
    safe (inside a) (out b) (inside c) (out d) ab ac ad bc bd cd = mixed ac ab ad bd
    safe (inside a) (out b) (out c) (inside d) ab ac ad bc bd cd = mixed ad ab ac bc
    safe (out a) (inside b) (inside c) (out d) ab ac ad bc bd cd = mixed bc ab bd ad
    safe (out a) (inside b) (out c) (inside d) ab ac ad bc bd cd = mixed bd ab bc ac
    safe (out a) (out b) (inside c) (inside d) ab ac ad bc bd cd = mixed cd ac bc ab
    safe (inside a) (inside b) (inside c) d ab ac ad bc bd cd = triangle ab ac bc
    safe (inside a) (inside b) (out c) (inside d) ab ac ad bc bd cd = triangle ab ad bd
    safe (inside a) (out b) (inside c) (inside d) ab ac ad bc bd cd = triangle ac ad cd
    safe (out a) (inside b) (inside c) (inside d) ab ac ad bc bd cd = triangle bc bd cd
