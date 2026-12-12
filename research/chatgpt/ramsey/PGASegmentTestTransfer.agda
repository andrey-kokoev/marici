{-# OPTIONS --safe --cubical --guardedness #-}
module PGASegmentTestTransfer where

open import Cubical.Foundations.Prelude
open import Cubical.Algebra.CommRing.Instances.Int using (ℤCommRing)
open import Cubical.Tactics.CommRingSolver
import Cubical.Data.Int as Z
open import Agda.Builtin.Bool
import Agda.Builtin.Int as I
import Agda.Builtin.Equality as Built
import Cubical.Data.Equality.Conversion as Eq
import PGAMarkedReflection as M
import PGABoundaryReadback as B
import PGAWeightedMetricTransfer as W
import PGARepresentativeMetric as R
import PGAFrameScalePositive as F
import PGAMarkedSimilarityMatrix as S
open import PGASameLengthTransfer using (eq-test)
open import PGAIntegerStrictOrder using (Verdict; agree; map)
open import PGAIntegerFrameJoin using (point; section; to; minor; add; mul)
module V = R.V
open M.Point

-- True selects the dot product; false selects the signed determinant.
form : Bool → Z.ℤ → Z.ℤ → Z.ℤ → Z.ℤ → Z.ℤ
form true x y X Y = x Z.· X Z.+ y Z.· Y
form false x y X Y = x Z.· Y Z.- y Z.· X
value : Bool → V.V → V.V → V.V → V.V → Z.ℤ
value mode a b c d = form mode (W.P.dx a b) (W.P.dy a b) (W.P.dx c d) (W.P.dy c d)
val : Bool → M.Point → M.Point → M.Point → M.Point → Z.ℤ
val mode a b c d = value mode (point a) (point b) (point c) (point d)
test : Bool → M.Point → M.Point → M.Point → M.Point → Bool
test true = B.perp
test false = B.parallel
zero = Z.pos 0
self-sub : ∀ n → n Z.- n ≡ zero
self-sub n = solve! ℤCommRing
verdict : ∀ m a b c d → Verdict (val m a b c d ≡ zero) (test m a b c d)
verdict m a b c d = subst (λ z → Verdict (z ≡ zero) (test m a b c d)) coords raw where
  x₁ = B.dx a b
  y₁ = B.dy a b
  x₂ = B.dx c d
  y₂ = B.dy c d
  coords : form m (to x₁) (to y₁) (to x₂) (to y₂) ≡ val m a b c d
  coords i = form m (minor (x b) (w a) (x a) (w b) i) (minor (y b) (w a) (y a) (w b) i) (minor (x d) (w c) (x c) (w d) i) (minor (y d) (w c) (y c) (w d) i)
  check : ∀ h → Verdict (form h (to x₁) (to y₁) (to x₂) (to y₂) ≡ zero) (test h a b c d)
  check true = subst (λ z → Verdict (z ≡ zero) (B.perp a b c d)) (add (x₁ M.* x₂) (y₁ M.* y₂) ∙ cong₂ Z._+_ (mul x₁ x₂) (mul y₁ y₂)) (eq-test (x₁ M.* x₂ M.+ y₁ M.* y₂) (I.pos 0))
  check false = map (λ e → cong (Z._- r) (sym lpath ∙ e ∙ rpath) ∙ self-sub r) (λ e → lpath ∙ Z.-≡0 _ _ e ∙ sym rpath) (eq-test (x₁ M.* y₂) (y₁ M.* x₂)) where
    r = to y₁ Z.· to x₂
    lpath = mul x₁ y₂
    rpath = mul y₁ x₂
  raw = check m

keep : ∀ m a b c d A B C D s → R.NZ s → val m A B C D ≡ s Z.· val m a b c d → test m a b c d ≡ test m A B C D
keep m a b c d A B C D s nz path = agree (λ e → path ∙ cong (s Z.·_) e ∙ Z.·Comm s zero) (λ e → Z.isIntegralℤ s (val m a b c d) (sym path ∙ e) nz) (verdict m a b c d) (verdict m A B C D)
prod : Z.ℤ → Z.ℤ → Z.ℤ → Z.ℤ → Z.ℤ
prod r s t u = ((r Z.· s) Z.· t) Z.· u
invariant : ∀ m a b c d r s t u → R.NZ r → R.NZ s → R.NZ t → R.NZ u → test m a b c d ≡ test m (R.scale r a) (R.scale s b) (R.scale t c) (R.scale u d)
invariant m a b c d r s t u nr ns nt nu = keep m a b c d (R.scale r a) (R.scale s b) (R.scale t c) (R.scale u d) (prod r s t u) (W.nonzero-product _ u (W.nonzero-product _ t (W.nonzero-product r s nr ns) nt) nu) ((λ i → value m (section (V.scale r (point a)) i) (section (V.scale s (point b)) i) (section (V.scale t (point c)) i) (section (V.scale u (point d)) i)) ∙ poly m (point a) (point b) (point c) (point d)) where
  poly : ∀ h a b c d → value h (V.scale r a) (V.scale s b) (V.scale t c) (V.scale u d) ≡ prod r s t u Z.· value h a b c d
  poly true a b c d = solve! ℤCommRing
  poly false a b c d = solve! ℤCommRing
respects : ∀ m {a b c d A B C D} → R.Common a A → R.Common b B → R.Common c C → R.Common d D → test m a b c d ≡ test m A B C D
respects m {a} {b} {c} {d} {A} {B} {C} {D} (R.common r R′ nr nR e) (R.common s S′ ns nS f) (R.common t T′ nt nT g) (R.common u U′ nu nU h) = invariant m a b c d r s t u nr ns nt nu ∙ (λ i → test m (e i) (f i) (g i) (h i)) ∙ sym (invariant m A B C D R′ S′ T′ U′ nR nS nT nU)

module Transfer (u v : M.Point) (fu : F.Finite u) (fv : F.Finite v) (distinct : M.same u v ≡ false) (h : Bool) where
  module T = W.Marks u v fu fv distinct
  module Sim = S.Build u v
  f = Sim.apply h
  Pt = R.Transfer.Pt u v fu fv distinct h
  base = (Sim.k Z.· Sim.k) Z.· Sim.factor
  factor : Bool → Bool → Z.ℤ
  factor false false = Z.- base
  factor _ _ = base
  base-nz : R.NZ base
  base-nz = W.nonzero-product _ _ (W.nonzero-product _ _ T.k-nz T.k-nz) (λ e → bad (subst (zero O.<_) e (F.Marks.factor-positive u v fu fv distinct))) where
    import Cubical.Data.Int.Order as O
    bad = O.isIrrefl< {m = zero}
  nz : ∀ m H → R.NZ (factor m H)
  nz false false e = base-nz (sym (Z.-Involutive base) ∙ cong Z.-_ e)
  nz false true = base-nz
  nz true H = base-nz
  poly : ∀ m H x y X Y → form m (Sim.k Z.· T.T.X H x y) (Sim.k Z.· T.T.Y H x y) (Sim.k Z.· T.T.X H X Y) (Sim.k Z.· T.T.Y H X Y) ≡ factor m H Z.· form m x y X Y
  poly true true x y X Y = solve! ℤCommRing
  poly true false x y X Y = solve! ℤCommRing
  poly false true x y X Y = solve! ℤCommRing
  poly false false x y X Y = solve! ℤCommRing
  exact : ∀ m a b c d → test m a b c d ≡ test m (f a) (f b) (f c) (f d)
  exact m a b c d = keep m a b c d (f a) (f b) (f c) (f d) (factor m h) (nz m h) ((λ i → value m (T.image h a i) (T.image h b i) (T.image h c i) (T.image h d i)) ∙ (λ i → form m (T.T.ex h A B i) (T.T.ey h A B i) (T.T.ex h C D i) (T.T.ey h C D i)) ∙ poly m h (W.P.dx A B) (W.P.dy A B) (W.P.dx C D) (W.P.dy C D)) where
    A = point a
    B = point b
    C = point c
    D = point d
  law : ∀ m {a b c d A B C D} → Pt a A → Pt b B → Pt c C → Pt d D → test m a b c d Built.≡ test m A B C D
  law m {a} {b} {c} {d} e f′ g h′ = Eq.pathToEq (exact m a b c d ∙ respects m e f′ g h′)
  perp = law true
  parallel = law false
