{-# OPTIONS --cubical --safe #-}
module DiagonalBoundaryCapacity where

open import Agda.Builtin.Nat using (Nat; suc; _+_)
open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import PivotBankEnumeration
open Banks
open import DiagonalQuota using (_≤_; s; z; plus; anti)
open import OffDiagonalCapacity using (upper; module Quota)
open import WholePivotPanel using (skip)
open import TwoPivotAccounting using (seq)
open import PivotPanelQuota using (inv; cong)
import ConeHistoryEight as History
open import PentagonForwardMark using (Direction; north; east; south; west)

-- Delete the image of the marked slot before restricting an injection.
erase : ∀ {n} (p j : Fin (suc n)) → Apart p j → Fin n
erase head (tail j) ht = j
erase (tail p) head th = head′ p where
  head′ : ∀ {n} → Fin n → Fin n
  head′ head = head
  head′ (tail i) = head
erase {suc n} (tail p) (tail j) (tt h) = tail (erase p j h)
restore : ∀ {n} (p j : Fin (suc n)) (h : Apart p j) → skip p (erase p j h) ≡ j
restore head (tail j) ht = refl
restore (tail head) head th = refl
restore (tail (tail p)) head th = refl
restore {suc n} (tail p) (tail j) (tt h) = cong tail (restore p j h)
reflect : ∀ {n} (p : Fin (suc n)) (i j : Fin n) → Apart (skip p i) (skip p j) → Apart i j
reflect head i j (tt h) = h
reflect (tail p) head (tail j) h = ht
reflect (tail p) (tail i) head h = th
reflect (tail p) (tail i) (tail j) (tt h) = tt (reflect p i j h)

fit : ∀ {n m} (f : Fin n → Fin m) → (∀ {i j} → Apart i j → Apart (f i) (f j)) → n ≤ m
fit {0} f keep = z
fit {suc n} {0} f keep with f head
... | ()
fit {suc n} {suc m} f keep = s (fit reduced ok) where
  p = f head
  reduced : Fin n → Fin m
  reduced i = erase p (f (tail i)) (keep ht)
  ok : ∀ {i j} → Apart i j → Apart (reduced i) (reduced j)
  ok {i} {j} h = reflect p (reduced i) (reduced j) (move (restore p _ (keep ht)) (restore p _ (keep ht)) (keep (tt h))) where
    move : ∀ {a b c d : Fin (suc m)} → a ≡ b → c ≡ d → Apart b d → Apart a c
    move refl refl u = u

-- The source has the shape of the previous corner-and-spoke boundary.
-- Distinctness is about named vertices, not an assumed bank cardinality.
chart : Fin 8 → History.Vertex
chart head = History.c north
chart (tail head) = History.c east
chart (tail (tail head)) = History.c south
chart (tail (tail (tail head))) = History.c west
chart (tail (tail (tail (tail head)))) = History.s north
chart (tail (tail (tail (tail (tail head))))) = History.s east
chart (tail (tail (tail (tail (tail (tail head)))))) = History.s south
chart (tail (tail (tail (tail (tail (tail (tail head))))))) = History.s west
record Placement (m : Nat) : Set where
  field place : History.Vertex → Fin m
        separate : ∀ {i j} → Apart i j → Apart (place (chart i)) (place (chart j))
  occupied : 8 ≤ m
  occupied = fit (λ i → place (chart i)) separate

module Pivot {n} (g : Fin (suc n) → Fin (suc n) → Bool) (free : ∀ k → FourFree g k) (sym : At.Sym g free g) where
  open At g free using (q; module A; module B)
  redMax = upper true A.sub (λ i j → sym _ _) A.tri A.four
  blueMax = upper false B.sub (λ i j → sym _ _) B.tri B.four
  ceiling : n ≤ 16
  ceiling = carry (cover (split q)) (plus redMax blueMax) where
    carry : ∀ {u v w} → u ≡ v → u ≤ w → v ≤ w
    carry refl h = h
  fullFrom : Placement (r q) → Placement (b q) → n ≡ 16
  fullFrom redFrame blueFrame = seq (inv (cover (split q))) (join (anti redMax (Placement.occupied redFrame)) (anti blueMax (Placement.occupied blueFrame))) where
    join : ∀ {a b} → a ≡ 8 → b ≡ 8 → a + b ≡ 16
    join refl refl = refl

upper44 : ∀ n (g : Fin n → Fin n → Bool) → (free : ∀ k → FourFree g k) → (∀ i j → g i j ≡ g j i) → n ≤ 17
upper44 0 g free sym = z
upper44 (suc n) g free sym = s (Pivot.ceiling g free sym)

module FromBoundary {n} (g : Fin (suc (suc n)) → Fin (suc (suc n)) → Bool) (free : ∀ k → FourFree g k) (sym : At.Sym g free g)
                    (redFrame : Placement (r (At.q g free))) (blueFrame : Placement (b (At.q g free))) where
  full = Pivot.fullFrom g free sym redFrame blueFrame
  open Quota full g free sym public using (commonBlueQuota)
