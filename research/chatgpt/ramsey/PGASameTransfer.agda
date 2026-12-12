{-# OPTIONS --safe --cubical --guardedness #-}
module PGASameTransfer where

open import Cubical.Foundations.Prelude
import Cubical.Data.Int as Z
import Cubical.Data.Int.Order as O
import Cubical.Data.Empty as E
open import Cubical.Data.Sigma using (_×_)
import Cubical.Data.Equality.Conversion as Eq
import Agda.Builtin.Equality as Built
import Agda.Builtin.Int as I
open import Agda.Builtin.Bool
import PGAMarkedReflection as M
import PGABoundaryReadback as B
import ReflectedPGACarrier as C
import PGASegmentTestTransfer as S
import PGASameLengthTransfer as L
import PGARepresentativeMetric as R
import PGAFrameScalePositive as F
import PGAWeightedMetricTransfer as W
open import PGAIntegerFrameJoin using (point; section; to; mul)
open import PGAIntegerStrictOrder using (Verdict; yes; no; agree; map)
open M.Point
zero = Z.pos 0

pair : ∀ {P Q : Type} {a b} → Verdict P a → Verdict Q b → Verdict (P × Q) (C.and a b)
pair (yes p) (yes q) = yes (p , q)
pair (yes p) (no n) = no λ t → n (snd t)
pair (no n) q = no λ t → n (fst t)
minor-test : ∀ x w X W → Verdict (to X Z.· to w Z.- to x Z.· to W ≡ zero) (C.eq (x M.* W) (X M.* w))
minor-test x w X W = map (λ e → cong (Z._- r) (sym (mul X w) ∙ sym e ∙ mul x W) ∙ S.self-sub r) (λ e → mul x W ∙ sym (Z.-≡0 _ _ e) ∙ sym (mul X w)) (L.eq-test (x M.* W) (X M.* w)) where
  r = to x Z.· to W
norm : ∀ {a b u v} → Verdict (u ≡ zero) a → Verdict (v ≡ zero) b → Verdict (u Z.· u Z.+ v Z.· v ≡ zero) (C.and a b)
norm {u = u} {v} a b = convert (pair a b) where
  convert : ∀ {bit} → Verdict ((u ≡ zero) × (v ≡ zero)) bit → Verdict (u Z.· u Z.+ v Z.· v ≡ zero) bit
  convert (yes (e , f)) = yes (λ i → e i Z.· e i Z.+ f i Z.· f i)
  convert (no n) = no λ e → O.isIrrefl< {m = zero} (subst (zero O.<_) e (F.norm-positive u v (λ i j → n (i , j))))
invalid : M.Point → Bool
invalid p = C.eq (w p) (I.pos 0)
gate : Bool → Bool → Bool → Bool
gate false false t = t
gate _ _ _ = false
readback : ∀ p q → M.same p q ≡ gate (invalid p) (invalid q) (B.perp p q p q)
readback p@(M.pt x y w) q@(M.pt X Y W) with invalid p | invalid q
... | false | false = agree (λ e → e) (λ e → e) (norm (minor-test x w X W) (minor-test y w Y W)) (S.verdict true p q p q)
... | true | _ = refl
... | false | true = refl

weight-test : ∀ p q s → R.NZ s → to (w q) ≡ s Z.· to (w p) → invalid p ≡ invalid q
weight-test p q s nz e = agree (λ h → e ∙ cong (s Z.·_) h ∙ Z.·Comm s zero) (λ h → Z.isIntegralℤ s (to (w p)) (sym e ∙ h) nz) (L.eq-test (w p) (I.pos 0)) (L.eq-test (w q) (I.pos 0))
scaled : ∀ p s → R.NZ s → invalid p ≡ invalid (R.scale s p)
scaled p s nz = weight-test p (R.scale s p) s nz (cong R.V.V.z (section (R.V.scale s (point p))))
common : ∀ {p q} → R.Common p q → invalid p ≡ invalid q
common {p} {q} (R.common l r L R e) = scaled p l L ∙ cong invalid e ∙ sym (scaled q r R)

module Transfer (u v : M.Point) (fu : F.Finite u) (fv : F.Finite v) (distinct : M.same u v ≡ false) (h : Bool) where
  module T = S.Transfer u v fu fv distinct h
  module K = L.Transfer u v fu fv distinct h
  valid : ∀ {p P} → T.Pt p P → invalid p ≡ invalid P
  valid {p} e = weight-test p (T.f p) K.Sim.k K.T.k-nz (K.weight p) ∙ common e
  compare : ∀ {p P q Q} → T.Pt p P → T.Pt q Q → M.same p q Built.≡ M.same P Q
  compare {p} {P} {q} {Q} e f = Eq.pathToEq (readback p q ∙ cong₃ gate (valid {p} e) (valid {q} f) (Eq.eqToPath (T.perp {p} {q} {p} {q} e f e f)) ∙ sym (readback P Q))
