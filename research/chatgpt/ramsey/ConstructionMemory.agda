{-# OPTIONS --cubical --safe #-}
module ConstructionMemory where

open import Forecast using (Rule; Shape; Row; Graph; step; add; Future; Legal; shift; restrictLegal)

-- Work on the original labels throughout. A history carries its complete
-- specified rows. No observation of an illegal endpoint counts as a merge.
module History (r : Rule) (n : Shape) where
  data Run : Shape → Set where
    start : Run n
    extend : ∀ {m} → Run m → Row m → Run (step m)

  result : ∀ {m} → Run m → Graph n → Graph m
  result start g = g
  result (extend p x) g = add (result p g) x

  Kernel : ∀ {m} → Run m → Graph n → Graph n → Set
  Kernel p g h = Future r (result p g) (result p h)

  grow : ∀ {m} (p : Run m) x g h → Kernel p g h → Kernel (extend p x) g h
  grow p x g h = shift r (result p g) (result p h) x

  retain : ∀ {m} (p : Run m) g h → Future r g h → Kernel p g h
  retain start g h eq = eq
  retain (extend p x) g h eq = grow p x g h (retain p g h eq)

  module Target (T : Graph n → Graph n → Set) where
    Survives : ∀ {m} → Run m → Set
    Survives p = ∀ g h → Legal r (result p g) → Legal r (result p h) → Kernel p g h → T g h

    -- A decoder for each step needs to work only on reached states.
    compose : ∀ {m} (p : Run m) x → Survives p →
      (∀ g h → Legal r (result (extend p x) g) → Legal r (result (extend p x) h) →
        Kernel (extend p x) g h → Kernel p g h) → Survives (extend p x)
    compose p x earlier undo g h a b eq = earlier g h
      (restrictLegal {r = r} {result p g} {x} a)
      (restrictLegal {r = r} {result p h} {x} b) (undo g h a b eq)

    -- The same memory must work for all histories, with the history known.
    Saves : (Graph n → Graph n → Set) → Set
    Saves M = ∀ m (p : Run m) g h → Legal r (result p g) → Legal r (result p h) →
      Kernel p g h → M g h → T g h

  data Merge (g h : Graph n) : Set where
    via : ∀ {m} (p : Run m) → Legal r (result p g) → Legal r (result p h) →
      Kernel p g h → Merge g h

  data Chain (g : Graph n) : Graph n → Set where
    here : Chain g g
    more : ∀ {h k} → Chain g h → Merge h k → Chain g k

  module Invariant (T : Graph n → Graph n → Set) where
    respects : (∀ m (p : Run m) → Target.Survives T p) → ∀ g h → Merge g h → T g h
    respects all g h (via p a b eq) = all _ p g h a b eq

    propagate : (∀ g → T g g) → (∀ g h k → T g h → T h k → T g k) →
      (∀ g h → Merge g h → T g h) → ∀ g h → Chain g h → T g h
    propagate reflT transT edge g .g here = reflT g
    propagate reflT transT edge g k (more {h} path link) = transT g h k
      (propagate reflT transT edge g h path) (edge h k link)

    recover : (∀ g h → Chain g h → T g h) → ∀ m (p : Run m) → Target.Survives T p
    recover all m p g h a b eq = all g h (more here (via p a b eq))

    -- Memory is checked on direct merges, not the transitive closure.
    separate : ∀ M → Target.Saves T M → ∀ g h → Merge g h → M g h → T g h
    separate M saves g h (via p a b eq) = saves _ p g h a b eq
    sufficient : ∀ M → (∀ g h → Merge g h → M g h → T g h) → Target.Saves T M
    sufficient M test m p g h a b eq = test g h (via p a b eq)
