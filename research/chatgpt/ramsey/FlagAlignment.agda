{-# OPTIONS --cubical --safe #-}
module FlagAlignment where

open import Agda.Builtin.List
open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.Maybe
open import LiveGraphIso

-- Find a proposed partner by its directed endpoint flags. Repeated
-- flags can give a poor proposal; try still verifies the entire map.
seek : ∀ {A} (xs : List A) → (Slot xs → Flag) → Flag → Maybe (Slot xs)
seek [] _ _ = nothing
seek (_ ∷ xs) label k with flags k (label here)
... | just _ = just here
... | nothing = map there (seek xs (λ i → label (there i)) k)
partner : (g h : Graph) → Pos g → Maybe (Pos h)
partner g h i = seek (Graph.sites h) (flag h) (flag g i)
align : (g h : Graph) → Maybe (Iso g h)
align g h = try g h (partner g h) (partner h g)

-- Refine unmarked sites by their edges to the two marked ends. This
-- supplies a proposal only; verify still checks all signs and both ends.
refine : Flag → Bool → Bool → Flag
refine (arc false false) true false = bare
refine (arc false false) false true = arc true true
refine f _ _ = f
color : (g : Graph) → Pos g → Flag
color g i with Graph.mark g
... | bare = bare
... | arc a b = refine (flag g i) (Graph.edge g a (name i)) (Graph.edge g b (name i))
by : ∀ g h → (Pos g → Flag) → (Pos h → Flag) → Maybe (Iso g h)
by g h s t = try g h (λ i → seek (Graph.sites h) t (s i)) (λ j → seek (Graph.sites g) s (t j))
