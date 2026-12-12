{-# OPTIONS --safe --cubical --guardedness #-}
module PGAFrameScalePositive where

open import Cubical.Foundations.Prelude
open import Cubical.Data.Bool using (Bool; true; false; true≢false)
import Cubical.Data.Empty as E
import Cubical.Data.Int as Z
import Cubical.Data.Int.Order as O
import Agda.Builtin.Int as I
import Agda.Builtin.Nat as N
import PGAMarkedReflection as M
import ReflectedPGACarrier as C
open import PGAIntegerFrameJoin using (to; from; mul)
import PGAMarkedSimilarityMatrix as S

nat-self : ∀ n → (n N.== n) ≡ true
nat-self N.zero = refl
nat-self (N.suc n) = nat-self n
self : ∀ i → C.eq i i ≡ true
self (I.pos n) = nat-self n
self (I.negsuc n) = nat-self n
round : ∀ i → from (to i) ≡ i
round (I.pos n) = refl
round (I.negsuc n) = refl
eq-products : ∀ x w X W → to X Z.· to w Z.- to x Z.· to W ≡ Z.pos 0 → C.eq (x M.* W) (X M.* w) ≡ true
eq-products x w X W e = cong (C.eq (x M.* W)) path ∙ self (x M.* W)
  where
  path = sym (round (X M.* w)) ∙ cong from (mul X w ∙ Z.-≡0 _ _ e ∙ sym (mul x W)) ∙ round (x M.* W)

Finite : M.Point → Type
Finite p = C.eq (M.Point.w p) (I.pos 0) ≡ false
same-if : ∀ x y w X Y W → Finite (M.pt x y w) → Finite (M.pt X Y W) →
  C.eq (x M.* W) (X M.* w) ≡ true → C.eq (y M.* W) (Y M.* w) ≡ true → M.same (M.pt x y w) (M.pt X Y W) ≡ true
same-if x y w X Y W with C.eq w (I.pos 0) | C.eq W (I.pos 0)
... | true | _ = λ f _ _ _ → E.rec (true≢false f)
... | false | true = λ _ f _ _ → E.rec (true≢false f)
... | false | false = λ _ _ h k → cong₂ C.and h k

pos-suc : ∀ n → Z.pos 0 O.< Z.pos (N.suc n)
pos-suc n = O.suc-≤-suc O.zero-≤pos
positive-square : ∀ n → Z.pos 0 O.< Z.pos (N.suc n) Z.· Z.pos (N.suc n)
positive-square n = O.<-·o {m = Z.pos 0} {k = n} (pos-suc n)
negative-square : ∀ n → Z.pos 0 O.< Z.negsuc n Z.· Z.negsuc n
negative-square n = subst (Z.pos 0 O.<_) (sym (Z.negsuc·negsuc n n)) (positive-square n)
square≥0 : ∀ x → Z.pos 0 O.≤ x Z.· x
square≥0 (Z.pos N.zero) = O.isRefl≤
square≥0 (Z.pos (N.suc n)) = O.<-weaken (positive-square n)
square≥0 (Z.negsuc n) = O.<-weaken (negative-square n)

norm-positive : ∀ x y → (x ≡ Z.pos 0 → y ≡ Z.pos 0 → E.⊥) → Z.pos 0 O.< x Z.· x Z.+ y Z.· y
norm-positive (Z.pos N.zero) (Z.pos N.zero) apart = E.rec (apart refl refl)
norm-positive (Z.pos N.zero) (Z.pos (N.suc n)) apart = O.<-o+ {m = Z.pos 0} {o = Z.pos 0} (positive-square n)
norm-positive (Z.pos N.zero) (Z.negsuc n) apart = O.<-o+ {m = Z.pos 0} {o = Z.pos 0} (negative-square n)
norm-positive (Z.pos (N.suc n)) y apart = O.<-+-≤ {m = Z.pos 0} (positive-square n) (square≥0 y)
norm-positive (Z.negsuc n) y apart = O.<-+-≤ {m = Z.pos 0} (negative-square n) (square≥0 y)

module Marks (u v : M.Point) (fu : Finite u) (fv : Finite v) (distinct : M.same u v ≡ false) where
  open S.Build u v
  open M.Point u renaming (x to x; y to y; w to w)
  open M.Point v renaming (x to X; y to Y; w to W)
  not-both-zero : a ≡ Z.pos 0 → b ≡ Z.pos 0 → E.⊥
  not-both-zero e f = true≢false (sym (same-if x y w X Y W fu fv (eq-products x w X W e) (eq-products y w Y W f)) ∙ distinct)
  factor-positive : Z.pos 0 O.< factor
  factor-positive = norm-positive a b not-both-zero
