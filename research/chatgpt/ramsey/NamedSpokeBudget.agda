{-# OPTIONS --cubical --safe #-}
module NamedSpokeBudget where

open import Agda.Builtin.Bool
open import Agda.Builtin.Nat using (Nat; suc; _+_; _==_)
open import Agda.Builtin.Equality
open import PentagonForwardMark using (Direction; north; east; south; west)
import ConeHistoryEight as H
import SewnCornerSpoke as S
open import PivotBankEnumeration using (Fin; head; tail; flip; FourFree)
open import OffDiagonalCapacity using (upper; module Quota)
open import WholePivotPanel using (module Panel)
open import TwoPivotAccounting using (bit)
open import NamedCornerQuota using (module Seam)
open import SpokeRowDecoder using (Face; face; F; elimF; budget; decode; clear; fits)
open import SeamAnchorRows using (both)

-- Read four unknown contacts, leaving the retained contacts as a suffix.
fold : (Bool → Bool) → Face → Nat → Nat
fold f (face a b c d) k = bit (f a) + (bit (f b) + (bit (f c) + (bit (f d) + k)))
common : Face → Nat
common c = fold flip c 3
degree : Face → Face → Nat
degree c s = suc (fold (λ x → x) c (suc (fold (λ x → x) s 1)))
rule : Face → Face → Bool
rule c s = S.not (both (common c == 4) (degree c s == 8)) S.∨ budget c s
check : F (λ c → F (rule c)) ≡ true
check = refl
use : ∀ c s → common c ≡ 4 → degree c s ≡ 8 → budget c s ≡ true
use c s h k = take (common c) (degree c s) h k (elimF (rule c) (elimF (λ z → F (rule z)) check c) s) where
  take : ∀ n m → n ≡ 4 → m ≡ 8 → (S.not (both (n == 4) (m == 8)) S.∨ budget c s) ≡ true → budget c s ≡ true
  take .4 .8 refl refl t = t

module Actual (p : H.Vertex → H.Vertex → Bool) (free : ∀ k → FourFree (Seam.g p) k) (sym : ∀ i j → Seam.g p i j ≡ Seam.g p j i) where
  contacts : Direction → (Direction → H.Vertex) → Face
  contacts i v = face (f north) (f east) (f south) (f west) where
    f : Direction → Bool
    f j = p (H.s i) (v j)
  C D : Direction → Face
  C i = contacts i H.c
  D i = contacts i H.s
  module Q = Quota refl (Seam.g p) free sym
  module P = Panel refl (Seam.g p) free sym upper
  -- First-copy spokes follow second-copy spokes in the red bank.
  last4 : ∀ {n} → Direction → Fin (suc (suc (suc (suc n))))
  last4 north = head
  last4 east = tail head
  last4 south = tail (tail head)
  last4 west = tail (tail (tail head))
  shift4 : ∀ {n} → Fin n → Fin (suc (suc (suc (suc n))))
  shift4 i = tail (tail (tail (tail i)))
  bankSlot : Direction → Fin 8
  bankSlot i = shift4 (last4 i)
  siteSlot : Direction → Fin 16
  siteSlot i = shift4 (shift4 (bankSlot i))
  commonLaw : ∀ i → common (C i) ≡ 4
  commonLaw north = Q.commonBlueQuota (bankSlot north)
  commonLaw east = Q.commonBlueQuota (bankSlot east)
  commonLaw south = Q.commonBlueQuota (bankSlot south)
  commonLaw west = Q.commonBlueQuota (bankSlot west)
  degreeLaw : ∀ i → degree (C i) (D i) ≡ 8
  degreeLaw north = P.Mark.M.degree (siteSlot north) refl
  degreeLaw east = P.Mark.M.degree (siteSlot east) refl
  degreeLaw south = P.Mark.M.degree (siteSlot south) refl
  degreeLaw west = P.Mark.M.degree (siteSlot west) refl
  actualBudget : ∀ i → budget (C i) (D i) ≡ true
  actualBudget i = use (C i) (D i) (commonLaw i) (degreeLaw i)
  rowDecoder : ∀ i → clear (C i) (D i) ≡ true → fits (C i) (D i) ≡ true
  rowDecoder i = decode (C i) (D i) (actualBudget i)
