{-# OPTIONS --safe --cubical --guardedness #-}
module PGARepresentativeMetric where

open import Cubical.Foundations.Prelude hiding (lift)
open import Cubical.Algebra.CommRing.Instances.Int using (ℤCommRing)
open import Cubical.Tactics.CommRingSolver
import Cubical.Data.Int as Z
import Cubical.Data.Int.Order as O
import Cubical.Data.Empty as E
open import Cubical.Data.Sigma using (_×_)
open import Agda.Builtin.Bool
import Agda.Builtin.Nat as N
open import Cubical.Data.Bool using (false≢true)
import Cubical.Data.Equality.Conversion as Eq
import Agda.Builtin.Equality as Built
import Agda.Builtin.Int as I
import PGAMarkedReflection as M
import PGABoundaryReadback as B
import PGARootProjection as G
import ReflectedPGACarrier as C
import PGAMarkedSimilarityMatrix as S
import PGAFrameScalePositive as F
import PGAWeightedMetricTransfer as W
open import PGAIntegerFrameJoin using (point; raw; section; to; mul)
open import PGAIntegerStrictOrder using (agree; strict)
module V = W.P.V
NZ : Z.ℤ → Type
NZ s = s ≡ Z.pos 0 → E.⊥
scale : Z.ℤ → M.Point → M.Point
scale r o = raw (V.scale r (point o))
square : Z.ℤ → Z.ℤ
square n = n Z.· n
factor : Z.ℤ → Z.ℤ → Z.ℤ → Z.ℤ
factor r s t = square ((r Z.· s) Z.· t)
positive : ∀ r s t → NZ r → NZ s → NZ t → Z.pos 0 O.< factor r s t
positive r s t R S T = W.square-pos _ (W.nonzero-product _ t (W.nonzero-product r s R S) T)

-- These three operands have degree two in each input triple.
D : V.V → V.V → V.V → Z.ℤ
D o p q = W.P.value o p p q q
A : V.V → V.V → V.V → Z.ℤ
A o p q = W.P.value o p q p q
DistLaw : (V.V → V.V → V.V → Z.ℤ) → Type
DistLaw f = ∀ r s t o p q → f (V.scale r o) (V.scale s p) (V.scale t q) ≡ f o p q Z.· factor r s t
left : DistLaw D
left r s t o p q = solve! ℤCommRing
right : DistLaw (λ o p q → D o q p)
right r s t o p q = solve! ℤCommRing
angle : DistLaw A
angle r s t o p q = solve! ℤCommRing

lift : ∀ (f : V.V → V.V → V.V → Z.ℤ) (g : M.Point → M.Point → M.Point → I.Int) → DistLaw f →
  (∀ o p q → to (g o p q) ≡ f (point o) (point p) (point q)) → ∀ r s t o p q →
  to (g (scale r o) (scale s p) (scale t q)) ≡ to (g o p q) Z.· factor r s t
lift f g law path r s t o p q = path (scale r o) (scale s p) (scale t q) ∙ cong₃ f (section _) (section _) (section _) ∙ law r s t (point o) (point p) (point q) ∙ cong (Z._· factor r s t) (sym (path o p q))

compare : ∀ x y X Y z → Z.pos 0 O.< z → to X ≡ to x Z.· z → to Y ≡ to y Z.· z → B.lt x y ≡ B.lt X Y
compare x y X Y z pos e f = agree (λ h → transport (sym path) (O.0<o→<-·o {o = z} {m = to x} {n = to y} pos h)) (λ h → O.0<o→<-·o-cancel {o = z} {m = to x} {n = to y} pos (transport path h)) (strict x y) (strict X Y) where
  path = cong₂ O._<_ e f
Test = M.Point → M.Point → M.Point → Bool
Invariant : Test → Type
Invariant f = ∀ r s t → NZ r → NZ s → NZ t → ∀ o p q → f o p q ≡ f (scale r o) (scale s p) (scale t q)
closer : Invariant B.closer
closer r s t R S T o p q = compare (W.operand o p q) (W.operand o q p) (W.operand (scale r o) (scale s p) (scale t q)) (W.operand (scale r o) (scale t q) (scale s p)) (factor r s t) (positive r s t R S T) (lift D W.operand left W.operand-path r s t o p q) (lift (λ o p q → D o q p) (λ o p q → W.operand o q p) right (λ o p q → W.operand-path o q p) r s t o p q)
inward : Invariant G.inward
inward r s t R S T o p q = compare (I.pos 0) (W.signed o p q) (I.pos 0) (W.signed (scale r o) (scale s p) (scale t q)) (factor r s t) (positive r s t R S T) refl (lift A W.signed angle W.signed-path r s t o p q)
strip : Invariant G.strip
strip r s t R S T o p q = cong₂ C.and (inward r s t R S T o p q) (inward s r t S R T p o q)

-- A common multiple, not necessarily a direct integer rescaling.
record Common (p q : M.Point) : Type where
  constructor common
  field l r : Z.ℤ
        L : NZ l
        R : NZ r
        same : scale l p ≡ scale r q
nat-eq : ∀ i j → (i N.== j) ≡ true → i ≡ j
nat-eq N.zero N.zero e = refl
nat-eq N.zero (N.suc j) e = E.rec (false≢true e)
nat-eq (N.suc i) N.zero e = E.rec (false≢true e)
nat-eq (N.suc i) (N.suc j) e = cong N.suc (nat-eq i j e)
int-eq : ∀ i j → C.eq i j ≡ true → i ≡ j
int-eq (I.pos i) (I.pos j) e = cong I.pos (nat-eq i j e)
int-eq (I.negsuc i) (I.negsuc j) e = cong I.negsuc (nat-eq i j e)
int-eq (I.pos i) (I.negsuc j) e = E.rec (false≢true e)
int-eq (I.negsuc i) (I.pos j) e = E.rec (false≢true e)
both : ∀ a b → C.and a b ≡ true → (a ≡ true) × (b ≡ true)
both false b e = E.rec (false≢true e)
both true b e = refl , e

-- Cross-multiply by the opposite weight; neither weight must be positive.
from-same : ∀ p q → M.same p q ≡ true → Common p q
from-same p@(M.pt x y w) q@(M.pt X Y W) with C.eq w (I.pos 0) in ew | C.eq W (I.pos 0) in eW
... | true | _ = λ e → E.rec (false≢true e)
... | false | true = λ e → E.rec (false≢true e)
... | false | false = λ e → common (to W) (to w) (W.nz-weight q (Eq.eqToPath eW)) (W.nz-weight p (Eq.eqToPath ew)) (cong raw (V.xyz (coord x X (fst (bits e))) (coord y Y (snd (bits e))) (Z.·Comm (to W) (to w)))) where
  bits = both (C.eq (x M.* W) (X M.* w)) (C.eq (y M.* W) (Y M.* w))
  coord : ∀ i j → C.eq (i M.* W) (j M.* w) ≡ true → to W Z.· to i ≡ to w Z.· to j
  coord i j e = Z.·Comm (to W) (to i) ∙ sym (mul i W) ∙ cong to (int-eq _ _ e) ∙ mul j w ∙ Z.·Comm (to j) (to w)

respects : ∀ f → Invariant f → ∀ {o p q O P Q} → Common o O → Common p P → Common q Q → f o p q ≡ f O P Q
respects f inv (common a A na nA e) (common b B nb nB g) (common c C nc nC h) = inv a b c na nb nc _ _ _ ∙ cong₃ f e g h ∙ sym (inv A B C nA nB nC _ _ _)

module Transfer (u v : M.Point) (fu : F.Finite u) (fv : F.Finite v) (d : M.same u v ≡ false) (h : Bool) where
  module T = W.Marks u v fu fv d
  Pt : M.Point → M.Point → Type
  Pt p P = Common (S.Build.apply u v h p) P
  dist-law : ∀ {o p q O P Q} → Pt o O → Pt p P → Pt q Q → B.closer o p q ≡ B.closer O P Q
  dist-law {o} {p} {q} e f g = T.closer h o p q ∙ respects B.closer closer e f g
  strip-law : ∀ {o p q O P Q} → Pt o O → Pt p P → Pt q Q → G.strip o p q ≡ G.strip O P Q
  strip-law {o} {p} {q} e f g = T.strip h o p q ∙ respects G.strip strip e f g
  -- The existing transfer records use builtin equality, not Cubical paths.
  dist : ∀ {o p q O P Q} → Pt o O → Pt p P → Pt q Q → B.closer o p q Built.≡ B.closer O P Q
  dist {o} {p} {q} e f g = Eq.pathToEq (dist-law {o} {p} {q} e f g)
  inside : ∀ {o p q O P Q} → Pt o O → Pt p P → Pt q Q → G.strip o p q Built.≡ G.strip O P Q
  inside {o} {p} {q} e f g = Eq.pathToEq (strip-law {o} {p} {q} e f g)
