{-# OPTIONS --safe --cubical --guardedness #-}
module PGAWeightedMetricTransfer where

open import Cubical.Foundations.Prelude
open import Cubical.Algebra.CommRing
open import Cubical.Algebra.CommRing.Instances.Int using (ℤCommRing)
open import Cubical.Tactics.CommRingSolver
open import Agda.Builtin.Bool
import Agda.Builtin.Int as I
import Cubical.Data.Nat as N
open import Cubical.Data.Bool using (false≢true)
import Cubical.Data.Int as Z
import Cubical.Data.Int.Order as O
import Cubical.Data.Empty as E
import HomogeneousFrameChange as H
import PGAMarkedSimilarityMatrix as S
import PGAMarkedReflection as M
import PGABoundaryReadback as B
import PGARootProjection as Root
import ReflectedPGACarrier as C
import PGAFrameScalePositive as Pos
open import PGAIntegerFrameJoin using (to; from; back; point; minor; mul; add; section)
open import PGAIntegerStrictOrder using (scale-lt)

module Polynomial (R : CommRing ℓ-zero) where
  module V = H.Coordinates R
  open CommRingStr (snd R)
  open V.V
  dx dy : V.V → V.V → fst R
  dx o p = x p · z o - x o · z p
  dy o p = y p · z o - y o · z p
  dot₂ : fst R → fst R → fst R → fst R → fst R
  dot₂ x y X Y = x · X + y · Y
  value : V.V → V.V → V.V → V.V → V.V → fst R
  value o p q i j = dot₂ (dx o p) (dy o p) (dx o q) (dy o q) · (z i · z j)

  module Map (a b k tx ty : fst R) where
    mat : Bool → V.M
    mat true = V.cols (V.v a b 0r) (V.v (- b) a 0r) (V.v tx ty k)
    mat false = V.cols (V.v a b 0r) (V.v b (- a) 0r) (V.v tx ty k)
    f : Bool → V.V → V.V
    f h = V.act (mat h)
    weight : ∀ h p → z (f h p) ≡ k · z p
    weight true p = solve! R
    weight false p = solve! R
    X Y : Bool → fst R → fst R → fst R
    X true x y = a · x - b · y
    X false x y = a · x + b · y
    Y true x y = b · x + a · y
    Y false x y = b · x - a · y
    ex : ∀ h o p → dx (f h o) (f h p) ≡ k · X h (dx o p) (dy o p)
    ex true o p = solve! R
    ex false o p = solve! R
    ey : ∀ h o p → dy (f h o) (f h p) ≡ k · Y h (dx o p) (dy o p)
    ey true o p = solve! R
    ey false o p = solve! R
    scale = (k · k) · (k · k) · (a · a + b · b)
    poly : ∀ h x y l m w W → dot₂ (k · X h x y) (k · Y h x y) (k · X h l m) (k · Y h l m) · ((k · w) · (k · W)) ≡ (dot₂ x y l m · (w · W)) · scale
    poly true x y l m w W = solve! R
    poly false x y l m w W = solve! R
    law : ∀ h o p q i j → value (f h o) (f h p) (f h q) (f h i) (f h j) ≡ value o p q i j · scale
    law h o p q i j = (λ t → dot₂ (ex h o p t) (ey h o p t) (ex h o q t) (ey h o q t) · (weight h i t · weight h j t)) ∙ poly h _ _ _ _ _ _

module P = Polynomial ℤCommRing
open M.Point using (w; x; y)
rawDot : M.Point → M.Point → M.Point → I.Int
rawDot o p q = B.dx o p M.* B.dx o q M.+ B.dy o p M.* B.dy o q
operand : M.Point → M.Point → M.Point → I.Int
operand o p q = B.d2 o p M.* B.sq (w q)
signed : M.Point → M.Point → M.Point → I.Int
signed o p q = rawDot o p q M.* w p M.* w q

dot-path : ∀ o p q → to (rawDot o p q) ≡ P.dot₂ (P.dx (point o) (point p)) (P.dy (point o) (point p)) (P.dx (point o) (point q)) (P.dy (point o) (point q))
dot-path o p q = add (B.dx o p M.* B.dx o q) (B.dy o p M.* B.dy o q) ∙ cong₂ Z._+_ (mul (B.dx o p) (B.dx o q)) (mul (B.dy o p) (B.dy o q)) ∙ λ t → P.dot₂ (ex p t) (ey p t) (ex q t) (ey q t) where
  ex : ∀ p → to (B.dx o p) ≡ P.dx (point o) (point p)
  ex = λ p → minor (x p) (w o) (x o) (w p)
  ey : ∀ p → to (B.dy o p) ≡ P.dy (point o) (point p)
  ey = λ p → minor (y p) (w o) (y o) (w p)
operand-path : ∀ o p q → to (operand o p q) ≡ P.value (point o) (point p) (point p) (point q) (point q)
operand-path o p q = mul (B.d2 o p) (B.sq (w q)) ∙ cong₂ Z._·_ (dot-path o p p) (mul (w q) (w q))
signed-path : ∀ o p q → to (signed o p q) ≡ P.value (point o) (point p) (point q) (point p) (point q)
signed-path o p q = mul (rawDot o p q M.* w p) (w q) ∙ cong (Z._· to (w q)) (mul (rawDot o p q) (w p)) ∙ sym (Z.·Assoc (to (rawDot o p q)) (to (w p)) (to (w q))) ∙ cong (Z._· (to (w p) Z.· to (w q))) (dot-path o p q)

nz-weight : ∀ p → Pos.Finite p → to (w p) ≡ Z.pos 0 → E.⊥
nz-weight p fin e = false≢true (sym fin ∙ cong (λ t → C.eq t (I.pos 0)) (sym (Pos.round (w p)) ∙ cong from e))
nonzero-product : ∀ x y → (x ≡ Z.pos 0 → E.⊥) → (y ≡ Z.pos 0 → E.⊥) → x Z.· y ≡ Z.pos 0 → E.⊥
nonzero-product x y X Y e = Y (Z.isIntegralℤ x y e X)
square-pos : ∀ k → (k ≡ Z.pos 0 → E.⊥) → Z.pos 0 O.< k Z.· k
square-pos (Z.pos N.zero) n = E.rec (n refl)
square-pos (Z.pos (N.suc n)) _ = Pos.positive-square n
square-pos (Z.negsuc n) _ = Pos.negative-square n
positive-product : ∀ x y → Z.pos 0 O.< x → Z.pos 0 O.< y → Z.pos 0 O.< x Z.· y
positive-product x y X Y = O.0<o→<-·o {o = y} {m = Z.pos 0} {n = x} Y X

module Marks (u v : M.Point) (fu : Pos.Finite u) (fv : Pos.Finite v) (different : M.same u v ≡ false) where
  open S.Build u v
  module T = P.Map a b k (two Z.· to (x u) Z.· to (w v)) (two Z.· to (y u) Z.· to (w v))
  image : ∀ h p → point (apply h p) ≡ T.f h (point p)
  image true p = section (V.act (matrix true) (point p))
  image false p = section (V.act (matrix false) (point p))
  weighted : ∀ h o p q i j → P.value (point (apply h o)) (point (apply h p)) (point (apply h q)) (point (apply h i)) (point (apply h j)) ≡ P.value (point o) (point p) (point q) (point i) (point j) Z.· T.scale
  weighted h o p q i j = (λ t → P.value (image h o t) (image h p t) (image h q t) (image h i t) (image h j t)) ∙ T.law h (point o) (point p) (point q) (point i) (point j)
  k-nz = nonzero-product (two Z.· to (w u)) (to (w v)) (nonzero-product two (to (w u)) (λ e → N.snotz (Z.injPos e)) (nz-weight u fu)) (nz-weight v fv)
  k²-pos = square-pos k k-nz
  positive = positive-product ((k Z.· k) Z.· (k Z.· k)) factor (positive-product _ _ k²-pos k²-pos) (Pos.Marks.factor-positive u v fu fv different)
  s = from T.scale
  s-pos = subst (Z.pos 0 O.<_) (sym (back T.scale)) positive
  raw-path : ∀ m n → to n ≡ to m Z.· T.scale → m M.* s ≡ n
  raw-path m n e = sym (Pos.round (m M.* s)) ∙ cong from (mul m s ∙ cong (to m Z.·_) (back T.scale) ∙ sym e) ∙ Pos.round n
  operand-scale : ∀ h o p q → operand o p q M.* s ≡ operand (apply h o) (apply h p) (apply h q)
  operand-scale h o p q = raw-path (operand o p q) (operand (apply h o) (apply h p) (apply h q)) (operand-path (apply h o) (apply h p) (apply h q) ∙ weighted h o p p q q ∙ cong (Z._· T.scale) (sym (operand-path o p q)))
  closer : ∀ h o p q → B.closer o p q ≡ B.closer (apply h o) (apply h p) (apply h q)
  closer h o p q = scale-lt (operand o p q) (operand o q p) s s-pos ∙ cong₂ B.lt (operand-scale h o p q) (operand-scale h o q p)
  inward : ∀ h o p q → Root.inward o p q ≡ Root.inward (apply h o) (apply h p) (apply h q)
  inward h o p q = scale-lt (I.pos 0) (signed o p q) s s-pos ∙ cong₂ B.lt (raw-path (I.pos 0) (I.pos 0) refl) (raw-path (signed o p q) (signed (apply h o) (apply h p) (apply h q)) (signed-path (apply h o) (apply h p) (apply h q) ∙ weighted h o p q p q ∙ cong (Z._· T.scale) (sym (signed-path o p q))))
  strip : ∀ h o p q → Root.strip o p q ≡ Root.strip (apply h o) (apply h p) (apply h q)
  strip h o p q = cong₂ C.and (inward h o p q) (inward h p o q)
