{-# OPTIONS --safe --cubical --guardedness #-}
module PGASameLengthTransfer where

open import Cubical.Foundations.Prelude
open import Cubical.Algebra.CommRing.Instances.Int using (ℤCommRing)
open import Cubical.Tactics.CommRingSolver
import Cubical.Data.Int as Z
import Cubical.Data.Int.Order as O
import Cubical.Data.Empty as E
open import Cubical.Data.Bool using (false≢true)
import Cubical.Data.Equality.Conversion as Eq
import Agda.Builtin.Equality as Built
import Agda.Builtin.Int as I
open import Agda.Builtin.Bool
import PGAMarkedReflection as M
import PGABoundaryReadback as B
import PGAInheritedRelation as G
import ReflectedPGACarrier as C
import PGAMarkedSimilarityMatrix as S
import PGAFrameScalePositive as F
import PGAWeightedMetricTransfer as W
import PGARepresentativeMetric as R
open import PGAIntegerFrameJoin using (point; to; from; mul; section)
open import PGAIntegerStrictOrder using (Verdict; yes; no; agree)
module V = R.V
open M.Point using (w)
open V.V using (z)

eq-test : ∀ x y → Verdict (to x ≡ to y) (C.eq x y)
eq-test x y with C.eq x y in e
... | true = yes (cong to (R.int-eq x y (Eq.eqToPath e)))
... | false = no λ h → false≢true (sym (Eq.eqToPath e) ∙ cong (C.eq x) (sym (F.round y) ∙ cong from (sym h) ∙ F.round x) ∙ F.self x)
scaled-eq : ∀ x y X Y s → Z.pos 0 O.< s → to X ≡ to x Z.· s → to Y ≡ to y Z.· s → C.eq x y ≡ C.eq X Y
scaled-eq x y X Y s pos ex ey = agree (λ h → ex ∙ cong (Z._· s) h ∙ sym ey) back (eq-test x y) (eq-test X Y) where
  back : to X ≡ to Y → to x ≡ to y
  back h = O.isAntisym≤ (O.0<o→≤-·o-cancel {o = s} {m = to x} {n = to y} pos (subst ((to x Z.· s) O.≤_) p O.isRefl≤)) (O.0<o→≤-·o-cancel {o = s} {m = to y} {n = to x} pos (subst ((to y Z.· s) O.≤_) (sym p) O.isRefl≤)) where
    p = sym ex ∙ h ∙ ey

operand : M.Point → M.Point → M.Point → M.Point → I.Int
operand a b c d = B.d2 a b M.* B.sq (w c M.* w d)
value : V.V → V.V → V.V → V.V → Z.ℤ
value a b c d = W.P.value a b b c d Z.· (z c Z.· z d)
chart : ∀ a b c d → to (operand a b c d) ≡ value (point a) (point b) (point c) (point d)
chart a b c d = mul (B.d2 a b) (B.sq cd) ∙ cong₂ Z._·_ (W.dot-path a b b) (mul cd cd ∙ cong₂ Z._·_ (mul (w c) (w d)) (mul (w c) (w d))) ∙ rearr (W.P.dot₂ dx dy dx dy) (to (w c) Z.· to (w d)) where
  dx = W.P.dx (point a) (point b)
  dy = W.P.dy (point a) (point b)
  cd = w c M.* w d
  rearr : ∀ x y → x Z.· (y Z.· y) ≡ (x Z.· y) Z.· y
  rearr x y = solve! ℤCommRing

factor : Z.ℤ → Z.ℤ → Z.ℤ → Z.ℤ → Z.ℤ
factor r s t u = R.square (((r Z.· s) Z.· t) Z.· u)
scaled : ∀ a b c d r s t u → to (operand (R.scale r a) (R.scale s b) (R.scale t c) (R.scale u d)) ≡ to (operand a b c d) Z.· factor r s t u
scaled a b c d r s t u = chart (R.scale r a) (R.scale s b) (R.scale t c) (R.scale u d) ∙ (λ i → value (section (V.scale r (point a)) i) (section (V.scale s (point b)) i) (section (V.scale t (point c)) i) (section (V.scale u (point d)) i)) ∙ poly (point a) (point b) (point c) (point d) ∙ cong (Z._· factor r s t u) (sym (chart a b c d)) where
  poly : ∀ a b c d → value (V.scale r a) (V.scale s b) (V.scale t c) (V.scale u d) ≡ value a b c d Z.· factor r s t u
  poly a b c d = solve! ℤCommRing
invariant : ∀ a b c d r s t u → R.NZ r → R.NZ s → R.NZ t → R.NZ u → G.sameLength a b c d ≡ G.sameLength (R.scale r a) (R.scale s b) (R.scale t c) (R.scale u d)
invariant a b c d r s t u nr ns nt nu = scaled-eq (operand a b c d) (operand c d a b) (operand A B C D) (operand C D A B) _ positive (scaled a b c d r s t u) (scaled c d a b t u r s ∙ cong (to (operand c d a b) Z.·_) swap) where
  A = R.scale r a
  B = R.scale s b
  C = R.scale t c
  D = R.scale u d
  positive = W.square-pos _ (W.nonzero-product _ u (W.nonzero-product _ t (W.nonzero-product r s nr ns) nt) nu)
  swap : factor t u r s ≡ factor r s t u
  swap = solve! ℤCommRing
respects : ∀ {a b c d A B C D} → R.Common a A → R.Common b B → R.Common c C → R.Common d D → G.sameLength a b c d ≡ G.sameLength A B C D
respects {a} {b} {c} {d} {A} {B} {C} {D} (R.common r R′ nr nR e) (R.common s S′ ns nS f) (R.common t T′ nt nT g) (R.common u U′ nu nU h) = invariant a b c d r s t u nr ns nt nu ∙ (λ i → G.sameLength (e i) (f i) (g i) (h i)) ∙ sym (invariant A B C D R′ S′ T′ U′ nR nS nT nU)

module Transfer (u v : M.Point) (fu : F.Finite u) (fv : F.Finite v) (distinct : M.same u v ≡ false) (h : Bool) where
  module T = W.Marks u v fu fv distinct
  module Sim = S.Build u v
  f = Sim.apply h
  Pt = R.Transfer.Pt u v fu fv distinct h
  weight : ∀ p → z (point (f p)) ≡ Sim.k Z.· z (point p)
  weight p = cong z (T.image h p) ∙ T.T.weight h (point p)
  k² = Sim.k Z.· Sim.k
  multiplier = T.T.scale Z.· k²
  image : ∀ a b c d → to (operand (f a) (f b) (f c) (f d)) ≡ to (operand a b c d) Z.· multiplier
  image a b c d = chart (f a) (f b) (f c) (f d) ∙ cong₂ Z._·_ (T.weighted h a b b c d) (cong₂ Z._·_ (weight c) (weight d)) ∙ rearr (W.P.value (point a) (point b) (point b) (point c) (point d)) (z (point c)) (z (point d)) ∙ cong (Z._· multiplier) (sym (chart a b c d)) where
    rearr : ∀ x y z → (x Z.· T.T.scale) Z.· ((Sim.k Z.· y) Z.· (Sim.k Z.· z)) ≡ (x Z.· (y Z.· z)) Z.· multiplier
    rearr x y z = solve! ℤCommRing
  exact : ∀ a b c d → G.sameLength a b c d ≡ G.sameLength (f a) (f b) (f c) (f d)
  exact a b c d = scaled-eq (operand a b c d) (operand c d a b) (operand (f a) (f b) (f c) (f d)) (operand (f c) (f d) (f a) (f b)) multiplier (W.positive-product _ _ T.positive T.k²-pos) (image a b c d) (image c d a b)
  congruent : ∀ {a b c d A B C D} → Pt a A → Pt b B → Pt c C → Pt d D → G.sameLength a b c d Built.≡ G.sameLength A B C D
  congruent {a} {b} {c} {d} e f′ g h′ = Eq.pathToEq (exact a b c d ∙ respects e f′ g h′)
