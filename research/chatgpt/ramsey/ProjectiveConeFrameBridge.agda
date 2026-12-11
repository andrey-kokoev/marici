{-# OPTIONS --cubical --safe --guardedness #-}
module ProjectiveConeFrameBridge where

open import Cubical.Foundations.Prelude
open import Cubical.Algebra.CommRing
open import Cubical.Tactics.CommRingSolver
open import Cubical.Data.Bool using (Bool; true; false; isSetBool)
open import Cubical.Relation.Nullary using (Dec; yes; no; ¬_)
import Cubical.Data.Empty as Empty
import Cubical.HITs.SetQuotients as S
open import Cubical.Data.Equality.Conversion using (pathToEq; eqToPath)
import ConeFrameNaturality as N
import HomogeneousFrameChange as H

module Over (R : CommRing ℓ-zero) where
  open H.Coordinates R
  open CommRingStr (snd R)
  NZ : K → Type
  NZ s = ¬ (s ≡ 0r)
  module Domain (dec : (s : K) → Dec (s ≡ 0r))
                (mul : ∀ {s t} → NZ s → NZ t → NZ (s · t)) where
    test : K → Bool
    test s with dec s
    ... | yes _ = true
    ... | no _ = false
    invariant : ∀ s t → NZ s → test (s · t) ≡ test t
    invariant s t ns with dec (s · t) | dec t
    ... | yes _ | yes _ = refl
    ... | no _ | no _ = refl
    ... | yes e | no n = Empty.rec (mul ns n e)
    ... | no n | yes e = Empty.rec (n (cong (s ·_) e ∙ (solve! R)))

    -- The zero class totalizes undefined crosses. It is not a projective point.
    Rel : V → V → Type
    Rel p q = Σ[ s ∈ K ] Σ[ n ∈ NZ s ] (scale s p ≡ q)
    Carrier = V S./ Rel
    dropScale : ∀ s → NZ s → ∀ p → Path Carrier S.[ scale s p ] S.[ p ]
    dropScale s n p = sym (S.eq/ _ _ (s , n , refl))
    abstract
      cross₁ : ∀ s p q → cross (scale s p) q ≡ scale s (cross p q)
      cross₁ s p q = xyz (solve! R) (solve! R) (solve! R)
      cross₂ : ∀ s p q → cross p (scale s q) ≡ scale s (cross p q)
      cross₂ s p q = xyz (solve! R) (solve! R) (solve! R)
      dot₁ : ∀ s p q → dot (scale s p) q ≡ s · dot p q
      dot₁ s p q = solve! R
      dot₂ : ∀ s p q → dot p (scale s q) ≡ s · dot p q
      dot₂ s p q = solve! R
      adjDet : ∀ m → det (adjMatrix m) ≡ det m · det m
      adjDet m = solve! R
    bracket : Carrier → Carrier → Carrier
    bracket = S.rec2 S.squash/ (λ p q → S.[ cross p q ])
      (λ p p′ q (s , n , e) → sym (dropScale s n _) ∙ cong S.[_] (sym (cross₁ s p q) ∙ cong (λ t → cross t q) e))
      (λ p q q′ (s , n , e) → sym (dropScale s n _) ∙ cong S.[_] (sym (cross₂ s p q) ∙ cong (cross p) e))
    incident : Carrier → Carrier → Bool
    incident = S.rec2 isSetBool (λ p q → test (dot p q))
      (λ p p′ q (s , n , e) → sym (invariant s _ n) ∙ cong test (sym (dot₁ s p q) ∙ cong (λ t → dot t q) e))
      (λ p q q′ (s , n , e) → sym (invariant s _ n) ∙ cong test (sym (dot₂ s p q) ∙ cong (dot p) e))
    G : N.Geometry
    G = record { Point = Carrier ; Line = Carrier ; join = bracket ; meet = bracket ; on = incident }
    apply : M → Carrier → Carrier
    apply m = S.rec S.squash/ (λ p → S.[ act m p ]) λ p q (s , n , e) → sym (dropScale s n _) ∙ cong S.[_] (sym (linear m s p) ∙ cong (act m) e)
    matrixMap : ∀ m → NZ (det m) → N.Map G G
    N.Map.pt (matrixMap m n) = apply m
    N.Map.ln (matrixMap m n) = apply (co m)
    N.Map.joins (matrixMap m n) p q = pathToEq (S.elimProp2 {P = λ x y → apply (co m) (bracket x y) ≡ bracket (apply m x) (apply m y)} (λ _ _ → S.squash/ _ _) (λ a b → cong S.[_] (sym (joins m a b))) p q)
    N.Map.meets (matrixMap m n) p q = pathToEq (S.elimProp2 {P = λ x y → apply m (bracket x y) ≡ bracket (apply (co m) x) (apply (co m) y)} (λ _ _ → S.squash/ _ _) (λ a b → sym (cong S.[_] (meets m a b) ∙ dropScale _ n _)) p q)
    N.Map.incidence (matrixMap m n) p q = pathToEq (S.elimProp2 {P = λ x y → incident (apply m x) (apply (co m) y) ≡ incident x y} (λ _ _ → isSetBool _ _) (λ a b → cong test (incidence m a b) ∙ invariant _ _ n) p q)

    module M₀ = N.Map
    compose : N.Map G G → N.Map G G → N.Map G G
    M₀.pt (compose h k) p = M₀.pt k (M₀.pt h p)
    M₀.ln (compose h k) p = M₀.ln k (M₀.ln h p)
    M₀.joins (compose h k) p q = pathToEq (cong (M₀.ln k) (eqToPath (M₀.joins h p q)) ∙ eqToPath (M₀.joins k _ _))
    M₀.meets (compose h k) p q = pathToEq (cong (M₀.pt k) (eqToPath (M₀.meets h p q)) ∙ eqToPath (M₀.meets k _ _))
    M₀.incidence (compose h k) p q = pathToEq (eqToPath (M₀.incidence k _ _) ∙ eqToPath (M₀.incidence h p q))
    name : N.Name → Name
    name N.A = A
    name N.B = B
    name N.H = H
    name N.Q = Q
    Good : Frame → Type
    Good f = (n : Name) → NZ (weight f n)
    chartNZ : ∀ f → Good f → NZ (det (Frame.chart f))
    chartNZ f ok = subst NZ (sym (weightedDet (Frame.base f) _ _ _)) (mul (mul (mul (ok A) (ok B)) (ok H)) (ok Q))
    module Transport (f g : Frame) (ok : Good f) (ok′ : Good g) where
      i = adjMatrix (Frame.chart f)
      projectivity = compose (matrixMap i (subst NZ (sym (adjDet _) ) (mul (chartNZ f ok) (chartNZ f ok)))) (matrixMap (Frame.chart g) (chartNZ g ok′))
      names : ∀ n → M₀.pt projectivity S.[ raw f n ] ≡ S.[ raw g n ]
      names n = cong S.[_] (cong (act (Frame.chart g)) (matrixAdj _ _)) ∙ sym (dropScale _ (ok n) _) ∙ cong S.[_] (namedChange f g n) ∙ dropScale _ (chartNZ f ok) _ ∙ dropScale _ (ok′ n) _
      module Result = N.Compare projectivity (λ n → S.[ raw f (name n) ]) (λ n → S.[ raw g (name n) ]) (λ n → pathToEq (names (name n)))
      open Result public using (signs; ordered; mark)
