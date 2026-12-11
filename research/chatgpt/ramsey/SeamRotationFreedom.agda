{-# OPTIONS --cubical --safe #-}
module SeamRotationFreedom where

import ConeHistoryEight as H
open import PentagonForwardMark using (Direction; north; east; south; west)
open import SewnCornerSpoke
open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Equality

turn : H.Vertex → H.Vertex
turn (H.c i) = H.c (H.next i)
turn (H.s i) = H.s (H.next i)
rotate : Direction → H.Vertex → H.Vertex
rotate north x = x
rotate east x = turn x
rotate south x = turn (turn x)
rotate west x = turn (turn (turn x))
frame : Direction → Site → Site
frame d pole = pole
frame d (first x) = first x
frame d (second y) = second (rotate d y)
edge : Direction → Site → Site → Bool
edge d x y = red (frame d x) (frame d y)

all : {A : Set} → (A → Bool) → List A → Bool
all p [] = true
all p (x ∷ xs) with p x
... | true = all p xs
... | false = false
same : Bool → Bool → Bool
same true y = y
same false y = not y
phases = north ∷ east ∷ south ∷ west ∷ []

-- Compare every retained edge (both graphs and all pole contacts).
retained : Direction → Bool
retained d = all (λ x → all (λ y → same (edge d (second x) (second y)) (H.red x y)) H.vertices) H.vertices
firstFixed : ∀ d x y → edge d (first x) (first y) ≡ H.red x y
firstFixed d x y = refl
oldData : all (λ d → retained d) phases ≡ true
oldData = refl
poleData : all (λ d → all (λ x → same (edge d pole (second x)) (spoke x)) H.vertices) phases ≡ true
poleData = refl
legal : all (λ d → not (Check.tetra (edge d) true sites ∨ Check.tetra (edge d) false sites)) phases ≡ true
legal = refl

-- For each labelled cross-link the four rotations contain BOTH colors.
variableAt : H.Vertex → H.Vertex → Bool
variableAt x y = not ((all color phases) ∨ (all (λ d → not (color d)) phases)) where
  color : Direction → Bool
  color d = edge d (first x) (second y)
allCrossLinksVariable : all (λ x → all (variableAt x) H.vertices) H.vertices ≡ true
allCrossLinksVariable = refl

exampleRed : edge north (first (H.c north)) (second (H.c north)) ≡ true
exampleRed = refl
exampleBlue : edge east (first (H.c north)) (second (H.c north)) ≡ false
exampleBlue = refl
