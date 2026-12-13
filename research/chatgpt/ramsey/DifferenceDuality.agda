{-# OPTIONS --safe --without-K #-}
module DifferenceDuality where

open import Agda.Builtin.Nat using () renaming (Nat to Shape; zero to end; suc to step)
open import Agda.Builtin.Equality using (_≡_; refl)

-- Complete tables. Left omits the next coordinate; right includes it.
data Table : Shape → Set where
  zero one : Table end
  fork : ∀ {n} → Table n → Table n → Table (step n)

infixl 6 _+_
_+_ : ∀ {n} → Table n → Table n → Table n
zero + y = y
one + zero = one
one + one = zero
fork a b + fork c d = fork (a + c) (b + d)

cancel : ∀ {n} (a b : Table n) → a + (a + b) ≡ b
cancel zero b = refl
cancel one zero = refl
cancel one one = refl
cancel (fork a b) (fork c d) rewrite cancel a c | cancel b d = refl

swap : ∀ {n} (a b : Table n) → a + b ≡ b + a
swap zero zero = refl
swap zero one = refl
swap one zero = refl
swap one one = refl
swap (fork a b) (fork c d) rewrite swap a c | swap b d = refl

middle : ∀ {n} (a b c d : Table n) → (a + b) + (c + d) ≡ (a + c) + (b + d)
middle zero zero c d = refl
middle zero one zero d = refl
middle zero one one d = refl
middle one zero zero d = refl
middle one zero one zero = refl
middle one zero one one = refl
middle one one zero zero = refl
middle one one zero one = refl
middle one one one zero = refl
middle one one one one = refl
middle (fork a b) (fork c d) (fork e f) (fork g h)
  rewrite middle a c e g | middle b d f h = refl

M U C : ∀ {n} → Table n → Table n
M zero = zero
M one = one
M (fork a b) = fork (M a) (M a + M b)
U zero = zero
U one = one
U (fork a b) = fork (U a + U b) (U b)
C zero = zero
C one = one
C (fork a b) = fork (C b) (C a)

ones zeros origin : ∀ n → Table n
ones end = one
ones (step n) = fork (ones n) (ones n)
zeros end = zero
zeros (step n) = fork (zeros n) (zeros n)
origin end = one
origin (step n) = fork (origin n) (zeros n)

D : ∀ {n} → Table n → Table n
D {n} f = ones n + C f

self : ∀ {n} (f : Table n) → f + f ≡ zeros n
self zero = refl
self one = refl
self (fork a b) rewrite self a | self b = refl

atOrigin : ∀ n → M (ones n) ≡ origin n
atOrigin end = refl
atOrigin (step n) rewrite atOrigin n | self (origin n) = refl

linear : ∀ {n} (x y : Table n) → M (x + y) ≡ M x + M y
linear zero zero = refl
linear zero one = refl
linear one zero = refl
linear one one = refl
linear (fork a b) (fork c d) rewrite linear a c | linear b d | middle (M a) (M c) (M b) (M d) = refl

inverse : ∀ {n} (f : Table n) → M (M f) ≡ f
inverse zero = refl
inverse one = refl
inverse (fork a b) rewrite linear (M a) (M b) | inverse a | inverse b | cancel a b = refl

upper : ∀ {n} (x y : Table n) → U (x + y) ≡ U x + U y
upper zero zero = refl
upper zero one = refl
upper one zero = refl
upper one one = refl
upper (fork a b) (fork c d) rewrite upper a c | upper b d | middle (U a) (U c) (U b) (U d) = refl

complement : ∀ {n} (f : Table n) → M (C f) ≡ U (M f)
complement zero = refl
complement one = refl
complement (fork a b) rewrite complement a | complement b | upper (M a) (M b)
  | cancel (U (M a)) (U (M b)) | swap (U (M b)) (U (M a)) = refl

coefficients : ∀ {n} (f : Table n) → M (D f) ≡ origin n + U (M f)
coefficients {n} f rewrite linear (ones n) (C f) | atOrigin n | complement f = refl

conjugate : ∀ {n} (a : Table n) → M (D (M a)) ≡ origin n + U a
conjugate a rewrite coefficients (M a) | inverse a = refl
