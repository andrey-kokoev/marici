{-# OPTIONS --cubical --safe #-}
module WholePivotPanel where
open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.Nat using (Nat; suc; _+_)
open import PivotBankEnumeration
open Banks
open import TwoPivotAccounting using (count; bit; and; module Pair; seq; up)
open import DiagonalQuota using (_≤_; z; s; rs; rz; quota; sum; plus; id≤; cancel)
open import Agda.Builtin.List

skip : ∀ {n} → Fin (suc n) → Fin n → Fin (suc n)
skip head j = tail j
skip {suc n} (tail i) head = head
skip {suc n} (tail i) (tail j) = tail (skip i j)
miss : ∀ {n} (i : Fin (suc n)) (j : Fin n) → Apart i (skip i j)
miss head j = ht
miss (tail i) head = th
miss (tail i) (tail j) = tt (miss i j)
rev : ∀ {n} {i j : Fin n} → Apart i j → Apart j i
rev ht = th
rev th = ht
rev (tt p) = tt (rev p)
keep : ∀ {n} (i : Fin (suc n)) {j k} → Apart j k → Apart (skip i j) (skip i k)
keep head p = tt p
keep (tail i) ht = ht
keep (tail i) th = th
keep (tail i) (tt p) = tt (keep i p)
module Move {n} (i : Fin (suc n)) where
  at : Fin (suc (suc n)) → Fin (suc (suc n))
  at head = head
  at (tail head) = tail i
  at (tail (tail j)) = tail (skip i j)
  ok : ∀ {j k} → Apart j k → Apart (at j) (at k)
  ok {k = tail head} ht = ht
  ok {k = tail (tail _)} ht = ht
  ok {tail head} th = th
  ok {tail (tail _)} th = th
  ok (tt (ht {i = j})) = tt (miss i j)
  ok (tt (th {i = j})) = tt (rev (miss i j))
  ok (tt (tt p)) = tt (keep i p)

omit : ∀ {n} (i : Fin (suc n)) (f : Fin (suc n) → Bool) → f i ≡ false → count (suc n) f ≡ count n (λ j → f (skip i j))
omit head f e rewrite e = refl
omit {suc n} (tail i) f e rewrite omit i (λ j → f (tail j)) e = refl
filterR : ∀ {n r b} (t : Split n r b) (p a : Fin n → Bool) → (∀ i → p (L t i) ≡ true) → (∀ i → p (R t i) ≡ false) → count n (λ j → and (flip (p j)) (a j)) ≡ count b (λ j → a (R t j))
filterR done p a l r = refl
filterR (left t) p a l r rewrite l head = filterR t (λ j → p (tail j)) (λ j → a (tail j)) (λ j → l (tail j)) r
filterR (right t) p a l r rewrite r head | filterR t (λ j → p (tail j)) (λ j → a (tail j)) l (λ j → r (tail j)) = refl

module Panel {n} (full : suc n ≡ 16) (g : Fin (suc (suc n)) → Fin (suc (suc n)) → Bool) (free : ∀ k → FourFree g k) (sym : At.Sym g free g) (upper : At.Bound g free) where
  p : Fin (suc n) → Bool
  p = λ j → g head (tail j)
  q = At.q g free
  module Mark (i : Fin (suc n)) (redEdge : p i ≡ true) where
    open Move i
    h : Fin (suc (suc n)) → Fin (suc (suc n)) → Bool
    h = λ j k → g (at j) (at k)
    lift : ∀ {k j u} → Edge h k j u → Edge g k (at j) (at u)
    lift (edge d e) = edge (ok d) e
    legal : ∀ k → FourFree h k
    legal k i j u v ij iu iv ju jv uv = free k _ _ _ _ (lift ij) (lift iu) (lift iv) (lift ju) (lift jv) (lift uv)
    module M = Pair full h legal (λ j k → sym (at j) (at k)) upper redEdge
    a f : Fin (suc n) → Bool
    a = λ j → flip (g (tail i) (tail j))
    f = λ j → and (flip (p j)) (a j)
    absent : f i ≡ false
    absent rewrite redEdge = refl
    raw : count (suc n) f ≤ 4
    raw rewrite omit i f absent = M.commonBlueCap
  module Row (x : Fin (r q)) where
    open Mark (L (split q) x) (red q x)
    bound : count (b q) (λ j → a (R (split q) j)) ≤ 4
    bound = carry (filterR (split q) p a (red q) (blue q)) raw where
      carry : ∀ {u v} → u ≡ v → u ≤ 4 → v ≤ 4
      carry refl c = c
