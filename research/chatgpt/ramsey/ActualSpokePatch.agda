{-# OPTIONS --cubical --safe #-}
module ActualSpokePatch where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.Nat using (suc)
open import PentagonForwardMark using (Direction; north; east; south; west)
import ConeHistoryEight as H
import SewnCornerSpoke as S
open import NamedCornerQuota using (module Seam; site)
open import NamedSpokeBudget using (module Actual)
open import SpokeRowDecoder using (Face; get; clear; fits; F; elimF; budget)
open import SeamAnchorRows using (both)
open import DiagonalIncidenceQuota using (Empty)
open import PivotBankEnumeration using (Fin; head; tail; Apart; ht; th; tt; FourFree; edge)

-- An opposite red spoke pair closes through the pole. An adjacent blue
-- spoke pair closes through either corner not incident to that pair.
okR : Bool → Bool → Bool
okR a b = S.not (both a b)
okB : Bool → Bool → Bool → Bool
okB a b c = a S.∨ (b S.∨ c)
constraints : (Direction → Bool) → (Direction → Bool) → Bool
constraints c s = both (okR (s north) (s south)) (both (okR (s east) (s west))
  (both (pair north east south west) (both (pair east south west north)
  (both (pair south west north east) (pair west north east south))))) where
  pair : Direction → Direction → Direction → Direction → Bool
  pair a b x y = both (okB (s a) (s b) (c x)) (okB (s a) (s b) (c y))
rule : Face → Face → Bool
rule c s = S.not (both (budget c s) (constraints (get c) (get s))) S.∨ clear c s
checked : F (λ c → F (rule c)) ≡ true
checked = refl
join : ∀ {a b} → a ≡ true → b ≡ true → both a b ≡ true
join refl refl = refl
redOK : ∀ a b → (a ≡ true → b ≡ true → Empty) → okR a b ≡ true
redOK false b f = refl
redOK true false f = refl
redOK true true f with f refl refl
... | ()
blueOK : ∀ a b c → (a ≡ false → b ≡ false → c ≡ false → Empty) → okB a b c ≡ true
blueOK true b c f = refl
blueOK false true c f = refl
blueOK false false true f = refl
blueOK false false false f with f refl refl refl
... | ()

instance
  hi : ∀ {n} {i : Fin n} → Apart head (tail i)
  hi = ht
  ih : ∀ {n} {i : Fin n} → Apart (tail i) head
  ih = th
  ii : ∀ {n} {i j : Fin n} → {{q : Apart i j}} → Apart (tail i) (tail j)
  ii {{q}} = tt q

module Rows (p : H.Vertex → H.Vertex → Bool) (free : ∀ k → FourFree (Seam.g p) k) (sym : ∀ i j → Seam.g p i j ≡ Seam.g p j i) where
  open Actual p free sym
  g = Seam.g p
  forbid : ∀ k i j x y → {{a : Apart i j}} {{b : Apart i x}} {{c : Apart i y}} {{d : Apart j x}} {{e : Apart j y}} {{f : Apart x y}} →
    g j x ≡ k → g j y ≡ k → g x y ≡ k → g i j ≡ k → g i x ≡ k → g i y ≡ k → Empty
  forbid k i j x y {{a}} {{b}} {{c}} {{d}} {{e}} {{f}} jx jy xy ij ix iy = free k i j x y (edge a ij) (edge b ix) (edge c iy) (edge d jx) (edge e jy) (edge f xy)
  src : Direction → Fin 17
  src i = tail (shift4 (shift4 (shift4 (last4 i))))
  sp co : Direction → Fin 17
  sp i = tail (shift4 (shift4 (last4 i)))
  co i = tail (last4 i)
  local : ∀ i → constraints (λ j → g (src i) (co j)) (λ j → g (src i) (sp j)) ≡ true
  local i = join (r north south refl refl refl (poleRed i)) (join (r east west refl refl refl (poleRed i))
    (join (join (b north east south refl refl refl) (b north east west refl refl refl))
    (join (join (b east south west refl refl refl) (b east south north refl refl refl))
    (join (join (b south west north refl refl refl) (b south west east refl refl refl))
          (join (b west north east refl refl refl) (b west north south refl refl refl)))))) where
    X = src i
    poleRed : ∀ t → g (src t) head ≡ true
    poleRed north = refl
    poleRed east = refl
    poleRed south = refl
    poleRed west = refl
    r : ∀ j k → {{a : Apart X (sp j)}} {{b : Apart X (sp k)}} {{d : Apart (sp j) (sp k)}} → g (sp j) (sp k) ≡ true → g head (sp j) ≡ true → g head (sp k) ≡ true → g X head ≡ true → okR (g X (sp j)) (g X (sp k)) ≡ true
    r j k {{a}} {{b}} {{d}} jk pj pk xp = redOK _ _ (forbid true X head (sp j) (sp k) {{th}} {{a}} {{b}} {{ht}} {{ht}} {{d}} pj pk jk xp)
    b : ∀ j k l → {{a : Apart X (sp j)}} {{h : Apart X (sp k)}} {{c : Apart X (co l)}} {{d : Apart (sp j) (sp k)}} {{e : Apart (sp j) (co l)}} {{f : Apart (sp k) (co l)}} → g (sp j) (sp k) ≡ false → g (sp j) (co l) ≡ false → g (sp k) (co l) ≡ false → okB (g X (sp j)) (g X (sp k)) (g X (co l)) ≡ true
    b j k l {{a}} {{h}} {{c}} {{d}} {{e}} {{f}} jk jl kl = blueOK _ _ _ (forbid false X (sp j) (sp k) (co l) {{a}} {{h}} {{c}} {{d}} {{e}} {{f}} jk jl kl)
  actual : ∀ i → constraints (get (C i)) (get (D i)) ≡ true
  actual north = local north
  actual east = local east
  actual south = local south
  actual west = local west
  patchClear : ∀ i → clear (C i) (D i) ≡ true
  patchClear i = apply (elimF (rule (C i)) (elimF (λ c → F (rule c)) checked (C i)) (D i)) where
    apply : rule (C i) (D i) ≡ true → clear (C i) (D i) ≡ true
    apply h rewrite actualBudget i | actual i = h
  decoded : ∀ i → fits (C i) (D i) ≡ true
  decoded i = rowDecoder i (patchClear i)
