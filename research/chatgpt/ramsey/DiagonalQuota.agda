{-# OPTIONS --cubical --safe #-}
module DiagonalQuota where

open import Agda.Builtin.Nat using (Nat; zero; suc; _+_)
open import Agda.Builtin.Equality
open import Agda.Builtin.Bool
open import Agda.Builtin.List

data _≤_ : Nat → Nat → Set where
  z : ∀ {n} → zero ≤ n
  s : ∀ {n m} → n ≤ m → suc n ≤ suc m
id≤ : ∀ n → n ≤ n
id≤ zero = z
id≤ (suc n) = s (id≤ n)
trans : ∀ {i j k} → i ≤ j → j ≤ k → i ≤ k
trans z q = z
trans (s p) (s q) = s (trans p q)
step : ∀ {i j} → i ≤ j → i ≤ suc j
step z = z
step (s p) = s (step p)
plus : ∀ {a b c d} → a ≤ b → c ≤ d → (a + c) ≤ (b + d)
plus {b = zero} z q = q
plus {b = suc b} z q = step (plus {b = b} z q)
plus (s p) q = s (plus p q)
anti : ∀ {a b} → a ≤ b → b ≤ a → a ≡ b
anti z z = refl
anti (s p) (s q) rewrite anti p q = refl
rs : ∀ a b → a + suc b ≡ suc (a + b)
rs zero b = refl
rs (suc a) b rewrite rs a b = refl
rz : ∀ a → a + 0 ≡ a
rz zero = refl
rz (suc a) rewrite rz a = refl
swap : ∀ a b c → a + (b + c) ≡ b + (a + c)
swap zero b c = refl
swap (suc a) b c rewrite rs b (a + c) | swap a b c = refl
assoc : ∀ a b c → (a + b) + c ≡ a + (b + c)
assoc zero b c = refl
assoc (suc a) b c rewrite assoc a b c = refl
cancel : ∀ a b k → (a + k) ≤ (b + k) → a ≤ b
cancel a b zero rewrite rz a | rz b = λ p → p
cancel a b (suc k) rewrite rs a k | rs b k = λ { (s p) → cancel a b k p }

sum : ∀ {A : Set} → List A → (A → Nat) → Nat
sum [] f = 0
sum (x ∷ xs) f = f x + sum xs f
mono : ∀ {A} (xs : List A) f g → (∀ x → f x ≤ g x) → sum xs f ≤ sum xs g
mono [] f g p = z
mono (x ∷ xs) f g p = plus (p x) (mono xs f g p)
dist : ∀ {A} (xs : List A) f g → sum xs (λ x → f x + g x) ≡ sum xs f + sum xs g
dist [] f g = refl
dist (x ∷ xs) f g rewrite dist xs f g | assoc (f x) (g x) (sum xs f + sum xs g) | swap (g x) (sum xs f) (sum xs g) | assoc (f x) (sum xs f) (g x + sum xs g) = refl
zeros : ∀ {A} (xs : List A) → sum xs (λ _ → 0) ≡ 0
zeros [] = refl
zeros (x ∷ xs) = zeros xs
transpose : ∀ {A B} (xs : List A) (ys : List B) (f : A → B → Nat) → sum ys (λ y → sum xs (λ x → f x y)) ≡ sum xs (λ x → sum ys (f x))
transpose [] ys f = zeros ys
transpose (x ∷ xs) ys f rewrite dist ys (f x) (λ y → sum xs (λ a → f a y)) | transpose xs ys f = refl

-- The saturated banks use the same shape of slots; slot names on
-- opposite banks need not denote the same vertices. Mark the first row.
quota : ∀ {A} (x : A) xs (f : A → A → Nat) k →
  let bank = x ∷ xs; row : A → Nat; row = λ a → sum bank (f a); col : A → Nat; col = λ b → sum bank (λ a → f a b)
  in (∀ a → row a ≤ k) → (∀ b → k ≤ col b) → row x ≡ k
quota x xs f k hi lo = anti (hi x) (cancel k (row x) budget bound) where
  bank = x ∷ xs
  row = λ a → sum bank (f a)
  col = λ b → sum bank (λ a → f a b)
  budget = sum xs (λ _ → k)
  symT : ∀ {i j : Nat} → i ≡ j → j ≡ i
  symT refl = refl
  total : sum bank (λ _ → k) ≤ sum bank row
  total rewrite (symT (transpose bank bank f)) = mono bank _ col lo
  bound : (k + budget) ≤ (row x + budget)
  bound = trans total (plus (id≤ (row x)) (mono xs row _ hi))

-- In a saturated pair of banks the opposite-color panel count equals
-- one (the pivot) plus the same-color internal degree. Both equations
-- count eight, with the same cross-bank same-color contribution r.
local-cap : ∀ r i b → (r + suc i) ≡ 8 → (r + b) ≡ 8 → i ≤ 3 → b ≤ 4
local-cap r i b e d p = subst (strip r b (suc i) (join d e)) (s p) where
  join : ∀ {a b c : Nat} → a ≡ c → b ≡ c → a ≡ b
  join refl refl = refl
  strip : ∀ r a b → r + a ≡ r + b → a ≡ b
  strip zero a b q = q
  strip (suc r) a b q = strip r a b (predEq q) where
    predEq : ∀ {i j} → suc i ≡ suc j → i ≡ j
    predEq refl = refl
  subst : ∀ {a b} → a ≡ b → b ≤ 4 → a ≤ 4
  subst refl q = q
