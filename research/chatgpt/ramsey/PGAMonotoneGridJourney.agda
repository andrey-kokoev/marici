{-# OPTIONS --safe --cubical #-}
module PGAMonotoneGridJourney where

open import Agda.Builtin.Nat using (Nat; zero; suc; _+_)
open import Agda.Builtin.Equality
open import PGAAbstractJourney using (Plane; module Walk)

-- Indices count increments from [1,1], not absolute clique sizes.
-- The final constructor records the last move. No diagonal move is legal.
data Path : Nat → Nat → Set where
  start : Path 0 0
  east : ∀ {i j} → Path i j → Path (suc i) j
  north : ∀ {i j} → Path i j → Path i (suc j)

-- Count the two disjoint choices of last move, without listing paths.
count : Nat → Nat → Nat
count zero j = 1
count (suc i) zero = 1
count (suc i) (suc j) = count i (suc j) + count (suc i) j

twenty : count 3 3 ≡ 20
twenty = refl

module Grid (π : Plane) where
  module W = Walk π
  open W using (State)

  -- Moves act on the current geometric state, not on a saved parent or
  -- on a proof of validity. Only the proofs need a validity hypothesis.
  record Moves : Set₁ where
    field
      Valid : Nat → Nat → State → Set
      seed : Valid 0 0 W.start
      E N undoE undoN : Nat → Nat → State → State
      stepE : ∀ {i j s} → Valid i j s → Valid (suc i) j (E i j s)
      stepN : ∀ {i j s} → Valid i j s → Valid i (suc j) (N i j s)
      cutE : ∀ {i j s} → Valid i j s → undoE i j (E i j s) ≡ s
      cutN : ∀ {i j s} → Valid i j s → undoN i j (N i j s) ≡ s

  module Run (m : Moves) where
    open Moves m
    up down : ∀ {i j} → Path i j → State → State
    up start s = s
    up (east {i} {j} p) s = E i j (up p s)
    up (north {i} {j} p) s = N i j (up p s)
    down start s = s
    down (east {i} {j} p) s = down p (undoE i j s)
    down (north {i} {j} p) s = down p (undoN i j s)

    valid : ∀ {i j} (p : Path i j) → Valid i j (up p W.start)
    valid start = seed
    valid (east p) = stepE (valid p)
    valid (north p) = stepN (valid p)

    tour : ∀ {i j} → Path i j → State → State
    tour p s = down p (up p s)

    once : ∀ {i j} (p : Path i j) → tour p W.start ≡ W.start
    once start = refl
    once (east p) rewrite cutE (valid p) = once p
    once (north p) rewrite cutN (valid p) = once p

    twice : (p q : Path 3 3) → tour q (tour p W.start) ≡ W.start
    twice p q rewrite once p = once q

    endpoint : (Audit : State → Set) → (∀ {s} → Valid 3 3 s → Audit s) →
               (p : Path 3 3) → Audit (up p W.start)
    endpoint Audit check p = check (valid p)
