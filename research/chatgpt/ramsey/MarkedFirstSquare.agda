{-# OPTIONS --cubical --safe #-}
module MarkedFirstSquare where

open import Agda.Builtin.Bool
open import Agda.Builtin.Nat using (Nat; zero; suc; _==_; _<_; _+_)
open import Agda.Builtin.List using (List; []; _∷_)
open import Agda.Builtin.Cubical.Path using (_≡_)
open import MarkedChain using (diagonal; eight; five; free; desc; _and_; same; Rows; _++_)
open import MarkedEntryRow using (edge; filter)

-- Common ambient labels: all four perimeter maps and the ascending
-- diagonal are literal inclusions. Pullback of the ambient sign is strict.
S = desc 5
A = desc 8
B = 15 ∷ 14 ∷ 13 ∷ S
V = desc 17
legal : Nat → Nat → Rows → Bool
legal l k vs = free diagonal true l vs and free diagonal false k vs
corners : (legal 3 3 S and (legal 3 4 A and (legal 4 3 B and legal 4 4 V))) ≡ true
corners _ = true

all : (Nat → Bool) → Rows → Bool
all p [] = true
all p (x ∷ xs) = p x and all p xs
agree : Rows → Rows → Bool
agree g vs = all (λ x → all (λ y → same (edge g x y) (edge diagonal x y)) vs) vs
oldPresentations : (agree five S and agree eight A) ≡ true
oldPresentations _ = true

-- Exhaust all eight-element images containing precisely the fixed five
-- plus three other distinct vertices. This is a proof audit, not a writer.
outside = filter (λ x → 4 < x) V
fits : Nat → Nat → Nat → Bool
fits x y z = legal 4 3 (x ∷ y ∷ z ∷ S)
only : Nat → Nat → Nat → Bool
only x y z with fits x y z
... | false = true
... | true = (x == 15) and ((y == 14) and (z == 13))
uniqueImage : all (λ x → all (λ y → all (only x y) (filter (λ z → z < y) outside)) (filter (λ y → y < x) outside)) outside ≡ true
uniqueImage _ = true

count : Rows → Nat
count [] = 0
count (_ ∷ xs) = suc (count xs)
degree : Rows → Nat → Nat
degree vs x = count (filter (edge diagonal x) vs)
-- The missing diagonal would have to reverse all signs on distinct
-- pairs. At vertex 1 that requires five neighbors among seven images.
sourceDegree : degree A 1 ≡ 2
sourceDegree _ = 2
allTargetDegrees : all (λ x → degree B x == 4) B ≡ true
allTargetDegrees _ = true
