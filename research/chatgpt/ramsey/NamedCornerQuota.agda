{-# OPTIONS --cubical --safe #-}
module NamedCornerQuota where

open import Agda.Builtin.Bool
open import Agda.Builtin.Nat using (Nat; suc; _+_; _==_)
open import Agda.Builtin.Equality
open import PentagonForwardMark using (Direction; north; east; south; west)
import ConeHistoryEight as H
import SewnCornerSpoke as S
open import PivotBankEnumeration using (Fin; head; tail; flip; FourFree; Edge; edge)
open import OffDiagonalCapacity using (module Quota)
open import PivotPanelQuota using (unedge; cong)
open import TwoPivotAccounting using (bit)
open import SpokeRowDecoder using (B; elimB)

-- Enumerate the retained shape with the pole first. The order merely
-- exposes the capacity theorem's bank projections by reduction.
cons : ∀ {n} → S.Site → (Fin n → S.Site) → Fin (suc n) → S.Site
cons x f head = x
cons x f (tail i) = f i
block : ∀ {n} → (Direction → S.Site) → (Fin n → S.Site) → Fin (suc (suc (suc (suc n)))) → S.Site
block f rest = cons (f north) (cons (f east) (cons (f south) (cons (f west) rest)))
site : Fin 17 → S.Site
site = cons S.pole (block (λ i → S.second (H.c i)) (block (λ i → S.first (H.c i))
       (block (λ i → S.second (H.s i)) (block (λ i → S.first (H.s i)) (λ ())))))
slot : Direction → Fin 8
slot north = head
slot east = tail head
slot south = tail (tail head)
slot west = tail (tail (tail head))

-- Only the seam varies. The two cross directions read the SAME function.
module Seam (p : H.Vertex → H.Vertex → Bool) where
  color : S.Site → S.Site → Bool
  color (S.first x) (S.second y) = p x y
  color (S.second y) (S.first x) = p x y
  color x y = S.red x y
  g : Fin 17 → Fin 17 → Bool
  g i j = color (site i) (site j)
  module Legal (free : ∀ k → FourFree g k) (sym : ∀ i j → g i j ≡ g j i) where
    dual : Fin 17 → Fin 17 → Bool
    dual i j = flip (g i j)
    lift : ∀ {k i j} → Edge dual k i j → Edge g (flip k) i j
    lift (edge h e) = edge h (unedge _ _ e)
    legal : ∀ k → FourFree dual k
    legal k i j u v a b c d e f = free (flip k) i j u v (lift a) (lift b) (lift c) (lift d) (lift e) (lift f)
    module Q = Quota refl dual legal (λ i j → cong flip (sym i j))
    contact : Direction → Direction → Bool
    contact j i = p (H.s i) (H.c j)
    -- Native quota after unfolding the pivot partition: one own spoke,
    -- followed by the four unknown contacts in the first copy.
    total : Bool → Bool → Bool → Bool → Nat
    total a b c d = suc (v a + (v b + (v c + (v d + 0)))) where
      v : Bool → Nat
      v = λ x → bit (flip (flip x))
    column : ∀ j → total (contact j north) (contact j east) (contact j south) (contact j west) ≡ 4
    column north = Q.commonBlueQuota (slot north)
    column east = Q.commonBlueQuota (slot east)
    column south = Q.commonBlueQuota (slot south)
    column west = Q.commonBlueQuota (slot west)

    oneBlue : Bool → Bool → Bool → Bool → Bool
    oneBlue a b c d = (bit (flip a) + (bit (flip b) + (bit (flip c) + bit (flip d)))) == 1
    test : Bool → Bool → Bool → Bool → Bool
    test a b c d = S.not (total a b c d == 4) S.∨ oneBlue a b c d
    checked : B (λ a → B (λ b → B (λ c → B (test a b c)))) ≡ true
    checked = refl
    readColumn : ∀ a b c d → total a b c d ≡ 4 → oneBlue a b c d ≡ true
    readColumn a b c d h = use (elimB (test a b c) (elimB (λ z → B (test a b z)) (elimB (λ y → B (λ z → B (test a y z))) (elimB (λ x → B (λ y → B (λ z → B (test x y z)))) checked a) b) c) d) where
      use : test a b c d ≡ true → oneBlue a b c d ≡ true
      use = subst′ (λ n → S.not (n == 4) S.∨ oneBlue a b c d ≡ true) h where
        subst′ : (P : Nat → Set) → ∀ {x y} → x ≡ y → P x → P y
        subst′ P refl t = t
    uniqueBlueSpoke : ∀ j → oneBlue (contact j north) (contact j east) (contact j south) (contact j west) ≡ true
    uniqueBlueSpoke j = readColumn (contact j north) (contact j east) (contact j south) (contact j west) (column j)
