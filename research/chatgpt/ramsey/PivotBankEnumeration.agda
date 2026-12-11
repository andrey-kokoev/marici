{-# OPTIONS --cubical --safe #-}
module PivotBankEnumeration where

open import Agda.Builtin.Nat using (Nat; zero; suc; _+_)
open import Agda.Builtin.Equality
open import Agda.Builtin.Bool
open import DiagonalQuota using (_≤_; rs; swap; rz)
open import DiagonalIncidenceQuota using (Empty; saturate)

data Fin : Nat → Set where
  head : ∀ {n} → Fin (suc n)
  tail : ∀ {n} → Fin n → Fin (suc n)

-- A partition consumes each nonpivot slot exactly once, preserving order.
data Split : Nat → Nat → Nat → Set where
  done : Split 0 0 0
  left : ∀ {n r b} → Split n r b → Split (suc n) (suc r) b
  right : ∀ {n r b} → Split n r b → Split (suc n) r (suc b)
cover : ∀ {n r b} → Split n r b → r + b ≡ n
cover done = refl
cover (left t) rewrite cover t = refl
cover (right {r = r} {b} t) rewrite rs r b | cover t = refl

-- Bank members are finite slots, not supplied vertex lists.
L : ∀ {n r b} → Split n r b → Fin r → Fin n
L (left t) head = head
L (left t) (tail i) = tail (L t i)
L (right t) i = tail (L t i)
R : ∀ {n r b} → Split n r b → Fin b → Fin n
R (right t) head = head
R (right t) (tail i) = tail (R t i)
R (left t) i = tail (R t i)

-- Apartness is structural, not a decision procedure for graph edges.
data Apart : ∀ {n} → Fin n → Fin n → Set where
  ht : ∀ {n} {i : Fin n} → Apart head (tail i)
  th : ∀ {n} {i : Fin n} → Apart (tail i) head
  tt : ∀ {n} {i j : Fin n} → Apart i j → Apart (tail i) (tail j)
keepL : ∀ {n r b} (t : Split n r b) {i j} → Apart i j → Apart (L t i) (L t j)
keepL (left t) ht = ht
keepL (left t) th = th
keepL (left t) (tt h) = tt (keepL t h)
keepL (right t) h = tt (keepL t h)
keepR : ∀ {n r b} (t : Split n r b) {i j} → Apart i j → Apart (R t i) (R t j)
keepR (right t) ht = ht
keepR (right t) th = th
keepR (right t) (tt h) = tt (keepR t h)
keepR (left t) h = tt (keepR t h)

record Banks {n} (f : Fin n → Bool) : Set where
  field r b : Nat; split : Split n r b
        red : ∀ i → f (L split i) ≡ true
        blue : ∀ i → f (R split i) ≡ false
open Banks
partition : ∀ n (f : Fin n → Bool) → Banks f
partition zero f = record { split = done ; red = λ () ; blue = λ () }
partition (suc n) f with partition n (λ i → f (tail i)) | f head in h
... | q | true = record { split = left (split q) ; red = λ { head → h ; (tail i) → red q i } ; blue = blue q }
... | q | false = record { split = right (split q) ; red = red q ; blue = λ { head → h ; (tail i) → blue q i } }

-- A bank edge must be between distinct slots. The color on a loop is ignored.
record Edge {n} (g : Fin n → Fin n → Bool) (k : Bool) (i j : Fin n) : Set where
  constructor edge
  field apart : Apart i j; color : g i j ≡ k
TriFree : ∀ {n} → (Fin n → Fin n → Bool) → Bool → Set
TriFree g k = ∀ i j u → Edge g k i j → Edge g k i u → Edge g k j u → Empty
FourFree : ∀ {n} → (Fin n → Fin n → Bool) → Bool → Set
FourFree g k = ∀ i j u v → Edge g k i j → Edge g k i u → Edge g k i v → Edge g k j u → Edge g k j v → Edge g k u v → Empty
flip : Bool → Bool
flip true = false
flip false = true

module At {n} (g : Fin (suc n) → Fin (suc n) → Bool) (free : ∀ k → FourFree g k) where
  q = partition n (λ i → g head (tail i))
  module Side {m} (k : Bool) (at : Fin m → Fin n) (keep : ∀ {i j} → Apart i j → Apart (at i) (at j))
              (marked : ∀ i → g head (tail (at i)) ≡ k) where
    sub : Fin m → Fin m → Bool
    sub = λ i j → g (tail (at i)) (tail (at j))
    lift : ∀ {c i j} → Edge sub c i j → Edge g c (tail (at i)) (tail (at j))
    lift (edge h e) = edge (tt (keep h)) e
    tri : TriFree sub k
    tri i j u ij iu ju = free k head _ _ _ (edge ht (marked i)) (edge ht (marked j)) (edge ht (marked u)) (lift ij) (lift iu) (lift ju)
    four : FourFree sub (flip k)
    four i j u v ij iu iv ju jv uv = free (flip k) _ _ _ _ (lift ij) (lift iu) (lift iv) (lift ju) (lift jv) (lift uv)
  module A = Side true (L (split q)) (keepL (split q)) (red q)
  module B = Side false (R (split q)) (keepR (split q)) (blue q)

  -- The preceding Ramsey theorem is an explicit reusable parameter.
  Sym : ∀ {m} → (Fin m → Fin m → Bool) → Set
  Sym f = ∀ i j → f i j ≡ f j i
  Bound = ∀ {m} k (f : Fin m → Fin m → Bool) → Sym f → TriFree f k → FourFree f (flip k) → m ≤ 8
  module Capacity (sym : Sym g) (upper : Bound) (full : n ≡ 16) where
    ra = upper true A.sub (λ i j → sym (tail (L (split q) i)) (tail (L (split q) j))) A.tri A.four
    ba = upper false B.sub (λ i j → sym (tail (R (split q) i)) (tail (R (split q) j))) B.tri B.four
    cap : r q + b q ≡ 16
    cap rewrite cover (split q) = full
    redSize = saturate (r q) (b q) 8 cap ra ba
    comm : ∀ a b → b + a ≡ a + b
    comm zero b = rz b
    comm (suc a) b rewrite rs b a | comm a b = refl
    rev : b q + r q ≡ 16
    rev rewrite comm (r q) (b q) = cap
    blueSize = saturate (b q) (r q) 8 rev ba ra
