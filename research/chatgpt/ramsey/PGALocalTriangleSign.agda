{-# OPTIONS --safe --cubical #-}
module PGALocalTriangleSign where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
import PGAInheritedRelation as I

neg : Bool → Bool
neg true = false
neg false = true
mul : Bool → Bool → Bool
mul true y = y
mul false y = neg y
sign : Bool → Bool → Bool → Bool
sign x y z = mul x (mul y z)

record Invariant (f : Bool → Bool → Bool → Bool) : Set where
  field constant : ∀ x → f x x x ≡ x
        switchXY : ∀ x y z → f (neg x) (neg y) z ≡ f x y z
        switchYZ : ∀ x y z → f x (neg y) (neg z) ≡ f x y z
-- The third switch is the composition of these two.
law : Invariant sign
Invariant.constant law true = refl
Invariant.constant law false = refl
Invariant.switchXY law true true true = refl
Invariant.switchXY law true true false = refl
Invariant.switchXY law true false true = refl
Invariant.switchXY law true false false = refl
Invariant.switchXY law false true true = refl
Invariant.switchXY law false true false = refl
Invariant.switchXY law false false true = refl
Invariant.switchXY law false false false = refl
Invariant.switchYZ law true true true = refl
Invariant.switchYZ law true true false = refl
Invariant.switchYZ law true false true = refl
Invariant.switchYZ law true false false = refl
Invariant.switchYZ law false true true = refl
Invariant.switchYZ law false true false = refl
Invariant.switchYZ law false false true = refl
Invariant.switchYZ law false false false = refl

infixr 3 _∙_
_∙_ : ∀ {A : Set} {x y z : A} → x ≡ y → y ≡ z → x ≡ z
refl ∙ q = q
module Unique (f : Bool → Bool → Bool → Bool) (l : Invariant f) where
  open Invariant l
  unique : ∀ x y z → f x y z ≡ sign x y z
  unique true true true = constant true
  unique false false false = constant false
  unique false false true = switchXY true true true ∙ constant true
  unique true true false = switchXY false false false ∙ constant false
  unique true false false = switchYZ true true true ∙ constant true
  unique false true true = switchYZ false false false ∙ constant false
  unique false true false = switchXY true false false ∙ switchYZ true true true ∙ constant true
  unique true false true = switchXY false true true ∙ switchYZ false false false ∙ constant false

-- Reject missing and conflicting evidence. Do not treat either as blue.
read : I.Evidence → I.Evidence → I.Evidence → I.Evidence
read (I.ev x bx) (I.ev y by) (I.ev z bz) with mul x bx | mul y by | mul z bz
... | false | false | false = I.ev (sign x y z) (neg (sign x y z))
... | _ | _ | _ = I.missing
