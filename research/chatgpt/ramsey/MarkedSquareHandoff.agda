{-# OPTIONS --cubical --safe #-}
module MarkedSquareHandoff where

open import Agda.Builtin.Bool using (Bool; true; false)
open import Agda.Builtin.Cubical.Path using (_≡_)
open import MarkedSquareFork

data Output (k : Increment) : Set where
  old : Old → Output k
  fresh : Fresh k → Output k

-- Disjoint layers encode the two nested subsets, so nesting needs no test.
data LayerName : Set where seed eightOnly later : LayerName

onSquare : Old → LayerName
onSquare (corner d) = eightOnly
onSquare (corner _) = seed
onSquare (spoke a) = seed
onSquare (spoke c) = seed
onSquare (spoke _) = eightOnly

handoff : ∀ {k} → Output k → LayerName
handoff (old o) = onSquare o
handoff (fresh _) = later

retain : ∀ k o → handoff (old {k} o) ≡ onSquare o
retain k o _ = onSquare o
