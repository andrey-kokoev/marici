{-# OPTIONS --cubical --safe #-}
module DiagonalIncidenceQuota where

open import DiagonalQuota
open import Agda.Builtin.Equality
open import Agda.Builtin.Nat using (Nat; suc; _+_)
open import Agda.Builtin.List
open import Agda.Builtin.Bool

data Empty : Set where
absurd : ∀ {A : Set} → Empty → A
absurd ()

-- Neighbors of the same color as the pivot edge, inside the near bank.
-- A missing edge (including a loop) need not have either color.
module Internal {V : Set} (E : Bool → V → V → Set) (p a : V) (k : Bool) where
  flip : Bool → Bool
  flip true = false
  flip false = true
  data Colored (x y : V) : Set where
    near : E k x y → Colored x y
    far : E (flip k) x y → Colored x y
  TetraFree = ∀ t w x y z → E t w x → E t w y → E t w z → E t x y → E t x z → E t y z → Empty
  record Common : Set where
    field v : V; pv : E k p v; av : E k a v
  open Common
  forced : TetraFree → E k p a → ∀ x y → Colored (v x) (v y) → E (flip k) (v x) (v y)
  forced law pa x y (near xy) = absurd (law k p a (v x) (v y) pa (pv x) (pv y) (av x) (av y) xy)
  forced law pa x y (far xy) = xy
  data AllFrom (x : Common) : List Common → Set where
    nil : AllFrom x []
    cons : ∀ {y ys} → Colored (v x) (v y) → AllFrom x ys → AllFrom x (y ∷ ys)
  data Distinct : List Common → Set where
    nil : Distinct []
    cons : ∀ {x xs} → AllFrom x xs → Distinct xs → Distinct (x ∷ xs)
  size : List Common → Nat
  size [] = 0
  size (_ ∷ xs) = suc (size xs)
  cap : TetraFree → E k p a → ∀ xs → Distinct xs → size xs ≤ 3
  cap law pa [] d = z
  cap law pa (x ∷ []) d = s z
  cap law pa (x ∷ y ∷ []) d = s (s z)
  cap law pa (x ∷ y ∷ u ∷ []) d = id≤ 3
  cap law pa (x ∷ y ∷ u ∷ w ∷ xs)
    (cons (cons xy (cons xu (cons xw _))) (cons (cons yu (cons yw _)) (cons (cons uw _) _))) =
    absurd (law (flip k) (v x) (v y) (v u) (v w) (f x y xy) (f x u xu) (f x w xw) (f y u yu) (f y w yw) (f u w uw))
    where f = forced law pa

-- If the two disjoint degree counts cover the entire boundary and
-- neither exceeds its off-diagonal bound, each attains that bound.
saturate : ∀ a b k → a + b ≡ k + k → a ≤ k → b ≤ k → a ≡ k
saturate a b k eq hi lo = anti hi (cancel k a k bound) where
  bound : (k + k) ≤ (a + k)
  bound = transport eq (plus (id≤ a) lo) where
    transport : ∀ {i j d} → i ≡ j → i ≤ d → j ≤ d
    transport refl q = q

-- Endpoint interface: r is the cross count matching the pivot edge,
-- b its complement, and d the entire degree in the other color.
module End {V : Set} (E : Bool → V → V → Set) (p a : V) (k : Bool) where
  open Internal E p a k
  bounded : TetraFree → E k p a → ∀ xs → Distinct xs → ∀ r b d →
    r + b ≡ 8 → (r + suc (size xs)) + d ≡ 16 →
    (r + suc (size xs)) ≤ 8 → d ≤ 8 → b ≤ 4
  bounded law pa xs distinct r b d panel cover hi lo = local-cap r (size xs) b
    (saturate _ d 8 cover hi lo) panel (cap law pa xs distinct)

complement : ∀ r b → r + b ≡ 8 → r ≤ 4 → 4 ≤ b
complement r b refl8 hi = peel (carry refl8 (plus hi (id≤ b))) where
  carry : ∀ {i j d} → i ≡ j → i ≤ d → j ≤ d
  carry refl q = q
  peel : (8 ≤ (4 + b)) → 4 ≤ b
  peel (s (s (s (s q)))) = q
