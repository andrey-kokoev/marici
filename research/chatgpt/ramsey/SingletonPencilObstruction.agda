{-# OPTIONS --cubical --safe #-}
module SingletonPencilObstruction where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import EmptyFrameObstruction using (V; a; b; c; d; e; f; g; vec; dot; all; same; Bottom; xor; triple; Bits; equal; and)

-- Keep the placed singleton a. The point matrix acts as
-- (x,y,z) -> (x,z,y+z); lines transform by the inverse transpose.
move line : V → V
move a = a
move b = c
move c = e
move e = b
move d = g
move g = f
move f = d
line a = a
line b = e
line e = c
line c = b
line d = f
line f = g
line g = d

M D : Bits → Bits
M (triple x y z) = triple x z (xor y z)
D (triple x y z) = triple x (xor y z) y
linear : all (λ v → and (equal (vec (move v)) (M (vec v))) (equal (vec (line v)) (D (vec v)))) ≡ true
linear = refl
orderThree : all (λ v → and (equal (vec (move (move (move v)))) (vec v)) (equal (vec (line (line (line v)))) (vec v))) ≡ true
orderThree = refl
preserves : all (λ p → all λ l → same (dot (vec p) (vec l)) (dot (vec (move p)) (vec (line l)))) ≡ true
preserves = refl

-- The pencil itself needs no choice: it is the family of lines on a.
OnRoot : V → Set
OnRoot l = dot (vec a) (vec l) ≡ false
noDirection : (l : V) → OnRoot l → line l ≡ l → Bottom
noDirection a ()
noDirection b _ ()
noDirection c _ ()
noDirection d ()
noDirection e _ ()
noDirection f ()
noDirection g ()

onlyRoot : (v : V) → move v ≡ v → v ≡ a
onlyRoot a _ = refl
onlyRoot b ()
onlyRoot c ()
onlyRoot d ()
onlyRoot e ()
onlyRoot f ()
onlyRoot g ()

-- Stronger than failure to order the four new vertices: even their
-- unordered set cannot be selected equivariantly in this plane. Each
-- orbit away from a has size three. Count the members of a stable set.
open import Agda.Builtin.Nat using (Nat; zero; suc; _+_)
weight : Bool → Nat
weight true = 1
weight false = 0
countNew : (V → Bool) → Nat
countNew s = weight (s b) + weight (s c) + weight (s e) + weight (s d) + weight (s g) + weight (s f)
notFour : (u v : Bool) → weight u + weight u + weight u + weight v + weight v + weight v ≡ 4 → Bottom
notFour false false ()
notFour false true ()
notFour true false ()
notFour true true ()
noFourNew : (s : V → Bool) → ((v : V) → s (move v) ≡ s v) → countNew s ≡ 4 → Bottom
noFourNew s stable n = notFour (s b) (s d) (reduce n) where
  reduce : countNew s ≡ 4 → weight (s b) + weight (s b) + weight (s b) + weight (s d) + weight (s d) + weight (s d) ≡ 4
  reduce rewrite stable c | stable b | stable g | stable d = λ q → q
