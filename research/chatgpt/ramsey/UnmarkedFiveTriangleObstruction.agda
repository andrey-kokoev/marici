{-# OPTIONS --cubical --safe #-}
module UnmarkedFiveTriangleObstruction where

open import Agda.Builtin.Equality
open import Agda.Builtin.Bool
open import Agda.Builtin.Nat using (Nat; zero; suc; _==_)

-- Normalized projective charts over F11: first nonzero entry is 1.
-- A nonzero coordinate is 2^k with k in Z/10; 2 generates F11*.
data Exp : Set where k0 k1 k2 k3 k4 k5 k6 k7 k8 k9 : Exp
step : Exp → Exp
step k0 = k1
step k1 = k2
step k2 = k3
step k3 = k4
step k4 = k5
step k5 = k6
step k6 = k7
step k7 = k8
step k8 = k9
step k9 = k0
iter : ∀ {X : Set} → Nat → (X → X) → X → X
iter zero f x = x
iter (suc n) f x = f (iter n f x)
data Coord : Set where z : Coord; nz : Exp → Coord
scale : Nat → Coord → Coord
scale n z = z
scale n (nz k) = nz (iter n step k)
data Point : Set where
  chartX : Coord → Coord → Point
  chartY : Coord → Point
  chartZ : Point
-- diag(1,4,16): in the y chart divide through by 4.
t : Point → Point
t (chartX y w) = chartX (scale 2 y) (scale 4 w)
t (chartY w) = chartY (scale 2 w)
t chartZ = chartZ

data Void : Set where
-- No moving coordinate returns after twelve steps. Finite calculation
-- on exponents only, not enumeration of configurations.
num : Exp → Nat
num k0 = 0
num k1 = 1
num k2 = 2
num k3 = 3
num k4 = 4
num k5 = 5
num k6 = 6
num k7 = 7
num k8 = 8
num k9 = 9
and : Bool → Bool → Bool
and true b = b
and false _ = false
all : (Exp → Bool) → Bool
all f = and (f k0) (and (f k1) (and (f k2) (and (f k3) (and (f k4) (and (f k5) (and (f k6) (and (f k7) (and (f k8) (f k9)))))))))
check : Nat → Exp → Bool
check n k = num (iter 12 (iter n step) k) == num k
or : Bool → Bool → Bool
or false b = b
or true _ = true
not : Bool → Bool
not true = false
not false = true
noReturn : all (λ k → not (or (check 2 k) (check 4 k))) ≡ true
noReturn = refl

-- Without naming any roles, use a four-slot presentation of the new
-- points. Closure permits ANY action on slots, even a non-permutation.
data Slot : Set where a b c d : Slot
table : Slot → Slot → Slot → Slot → Slot → Slot
table w x y v a = w
table w x y v b = x
table w x y v c = y
table w x y v d = v
index : Slot → Nat
index a = 0
index b = 1
index c = 2
index d = 3
univ : (Slot → Bool) → Bool
univ f = and (f a) (and (f b) (and (f c) (f d)))
-- After four steps every slot is periodic, with period dividing 12.
period : univ (λ w → univ λ x → univ λ y → univ λ z → univ λ i → let f = table w x y z in index (iter 4 f i) == index (iter 16 f i)) ≡ true
period = refl
