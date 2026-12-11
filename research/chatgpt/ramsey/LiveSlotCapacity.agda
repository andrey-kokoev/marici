{-# OPTIONS --cubical --safe #-}
module LiveSlotCapacity where

open import Agda.Builtin.Nat using (Nat; suc)
open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import IsolatedGraphMove
open import PivotBankEnumeration using (Fin; head; tail; Apart; ht; th; tt)
open import DiagonalBoundaryCapacity using (fit)
open import DiagonalQuota using (_≤_; s)
import BlindMarkedJourney as J
import RetainedEdgeJourney as R
import IncidenceChoiceInvariant as C

len : ∀ {A : Set} → List A → Nat
len [] = 0
len (_ ∷ xs) = suc (len xs)
index : ∀ {A} {xs : List A} → Slot xs → Fin (len xs)
index here = head
index (there i) = tail (index i)
slot : ∀ {A} (xs : List A) → Fin (len xs) → Slot xs
slot (_ ∷ _) head = here
slot (_ ∷ xs) (tail i) = there (slot xs i)
section : ∀ {A} (xs : List A) i → index (slot xs i) ≡ i
section (_ ∷ _) head = refl
section (_ ∷ xs) (tail i) = R.ap tail (section xs i)
retract : ∀ {A} {xs : List A} (i : Slot xs) → slot xs (index i) ≡ i
retract here = refl
retract (there i) = R.ap there (retract i)
neq : ∀ {n} {i j : Fin n} → Apart i j → i ≡ j → Void
neq ht ()
neq th ()
neq (tt p) refl = neq p refl
apart : ∀ {n} (i j : Fin n) → (i ≡ j → Void) → Apart i j
apart head head ne = absurd (ne refl)
apart head (tail _) _ = ht
apart (tail _) head _ = th
apart (tail i) (tail j) ne = tt (apart i j (λ p → ne (R.ap tail p)))
capacity : ∀ {g h} → Iso g h → len (J.Graph.sites g) ≤ len (J.Graph.sites h)
capacity {g} {h} e = fit fλ (λ {i} {j} p → apart (fλ i) (fλ j) (λ q → neq p (R.join (C.sym (leftλ i)) (R.join (R.ap invλ q) (leftλ j))))) where
  xs = J.Graph.sites g
  ys = J.Graph.sites h
  fλ : Fin (len xs) → Fin (len ys)
  fλ i = index (Iso.f e (slot xs i))
  invλ : Fin (len ys) → Fin (len xs)
  invλ j = index (Iso.inv e (slot ys j))
  leftλ : ∀ i → invλ (fλ i) ≡ i
  leftλ i = R.join (R.ap (λ j → index (Iso.inv e j)) (retract (Iso.f e (slot xs i)))) (R.join (R.ap index (Iso.left e (slot xs i))) (section xs i))
large : ∀ {k} → suc (suc (suc (suc (suc (suc k))))) ≤ 5 → Void
large (s (s (s (s (s ())))))
emptyRest : ∀ {X : Set} (xs : List X) → Iso (R.Output.result xs) R.birthPent → xs ≡ []
emptyRest [] e = refl
emptyRest (_ ∷ []) e = absurd (large (capacity e))
emptyRest (_ ∷ _ ∷ []) e = absurd (large (capacity e))
emptyRest (_ ∷ _ ∷ _ ∷ []) e = absurd (large (capacity e))
emptyRest (_ ∷ _ ∷ _ ∷ _ ∷ []) e = absurd (large (capacity e))
emptyRest (_ ∷ _ ∷ _ ∷ _ ∷ _ ∷ _) e = absurd (large (capacity e))
