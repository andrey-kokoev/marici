{-# OPTIONS --safe --cubical #-}
module PGAReflectedFour where

open import Agda.Builtin.Nat using (Nat; zero; suc; _+_; _*_; _-_; _==_)
open import Agda.Builtin.Bool using (Bool; true; false)
open import Agda.Builtin.Equality using (_≡_; refl)

-- Finite homogeneous points (x:y:1), translated so the mark starts at (0:0:1).
record Site : Set where
  constructor pt
  field x y : Nat
open Site

_and_ : Bool → Bool → Bool
true and b = b
false and b = false
infixr 5 _and_
not : Bool → Bool
not true = false
not false = true

same : Site → Site → Bool
same a b = (x a == x b) and (y a == y b)
four : Site → Site → Site → Site → Bool
four a b c d = not (same a b) and not (same a c) and not (same a d) and
               not (same b c) and not (same b d) and not (same c d)

-- Incidence with the join of two distinct finite points: determinant zero.
onJoin : Site → Site → Site → Bool
onJoin a b c = not (same a b) and
  ((x a * y b + x b * y c + x c * y a) == (x a * y c + x b * y a + x c * y b))

p q r s a u v : Site
p = pt 0 0
q = pt 2 0
r = pt 2 1
s = pt 1 2
a = pt 0 2
u = pt 2 3
v = pt 3 2

-- Graphs of the two reflections, not truncated-subtraction functions.
-- Mirror QR has x=2; mirror SA has y=2.
qr sa : Site → Site → Bool
qr b c = (y b == y c) and ((x b + x c) == 4)
sa b c = (x b == x c) and ((y b + y c) == 4)

diff : Nat → Nat → Nat
diff i j = (i - j) + (j - i)
sq : Nat → Nat
sq i = i * i
norm : Site → Site → Nat
norm b c = sq (diff (x b) (x c)) + sq (diff (y b) (y c))
markLength : Site → Site → Bool
markLength b c = norm b c == norm p q

incidences : (onJoin q r u and onJoin s a v) ≡ true
incidences = refl

data Empty : Set where
absurd : ∀ {B : Set} → Empty → B
absurd ()

data EitherGenerator : (Site → Site → Bool) → Set where
  vertical : EitherGenerator qr
  horizontal : EitherGenerator sa

-- A conditional statement about ANY extension on these chart sites. Geometry
-- does not assign red to a line. R is an undirected relation on endpoint pairs.
module Certificate (R : Site → Site → Bool)
  (sym : ∀ b c → R b c ≡ R c b)
  (seedRS : R r s ≡ true)
  (copyRS : ∀ (mirror : Site → Site → Bool) →
            -- Only the two generating mirrors used here are admitted.
            {isGenerator : EitherGenerator mirror} → ∀ b c →
            mirror r b ≡ true → mirror s c ≡ true → R b c ≡ R r s)
  (lengthRed : ∀ b c → markLength b c ≡ true → R b c ≡ true)
  (noRedFour : ∀ b c d e → four b c d e ≡ true →
     R b c ≡ true → R b d ≡ true → R b e ≡ true →
     R c d ≡ true → R c e ≡ true → R d e ≡ true → Empty)
  where
  trans : ∀ {B : Set} {i j k : B} → i ≡ j → j ≡ k → i ≡ k
  trans refl e = e
  rv : R r v ≡ true
  rv = trans (copyRS qr {vertical} r v refl refl) seedRS
  us : R u s ≡ true
  us = trans (copyRS sa {horizontal} u s refl refl) seedRS
  reject : R u v ≡ true → Empty
  reject = noRedFour r s u v refl seedRS (lengthRed r u refl) rv
                     (trans (sym s u) us) (lengthRed s v refl)
  decide : ∀ b → (b ≡ true → Empty) → b ≡ false
  decide false _ = refl
  decide true f = absurd (f refl)
  uv-blue : R u v ≡ false
  uv-blue = decide (R u v) reject
  vu-blue : R v u ≡ false
  vu-blue = trans (sym v u) uv-blue
