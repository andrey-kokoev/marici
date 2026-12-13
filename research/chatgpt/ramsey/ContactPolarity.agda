{-# OPTIONS --cubical --safe #-}
module ContactPolarity where

open import Forecast
open Both

-- Inclusion, not equality of predicate implementations.
Incl : ∀ {X : Set} → (X → Set) → (X → Set) → Set
Incl A B = ∀ x → A x → B x

module Polarity {X Y : Set} (R : X → Y → Set) where
  up : (X → Set) → Y → Set
  up A y = ∀ x → A x → R x y
  down : (Y → Set) → X → Set
  down B x = ∀ y → B y → R x y
  transpose : ∀ A B → Incl A (down B) → Incl B (up A)
  transpose A B h y b x a = h x a y b
  back : ∀ A B → Incl B (up A) → Incl A (down B)
  back A B h x a y b = h y b x a

  states : (X → Set) → X → Set
  states A = down (up A)
  tests : (Y → Set) → Y → Set
  tests B = up (down B)
  extend : ∀ A → Incl A (states A)
  extend A x a y h = h x a
  includeTest : ∀ B → Incl B (tests B)
  includeTest B y b x h = h y b
  monotone : ∀ A B → Incl A B → Incl (states A) (states B)
  monotone A B sub x h y k = h y (λ u a → k u (sub u a))
  monotoneTest : ∀ A B → Incl A B → Incl (tests A) (tests B)
  monotoneTest A B sub y h x k = h x (λ v a → k v (sub v a))

  -- Triple application recovers the original common observations.
  read : ∀ A → Incl (up (states A)) (up A)
  read A y h x a = h x (extend A x a)
  restore : ∀ A → Incl (up A) (up (states A))
  restore A = includeTest (up A)
  build : ∀ B → Incl (down (tests B)) (down B)
  build B x h y b = h y (includeTest B y b)
  rebuildStates : ∀ B → Incl (down B) (down (tests B))
  rebuildStates B = extend (down B)
  stable : ∀ A → Incl (states (states A)) (states A)
  stable A = build (up A)
  stableTest : ∀ B → Incl (tests (tests B)) (tests B)
  stableTest B = read (down B)

-- All finite plans are tests, including the empty plan (legality).
data Probe (n : Shape) : Set where
  probe : ∀ {t} → Plan n t → Probe n

module Futures (r : Rule) where
  holds : ∀ {n} → Graph n → Probe n → Set
  holds g (probe p) = Accept r g p
  module At (n : Shape) = Polarity (holds {n})

  module Evolution {n} (A : Graph n → Set) where
    -- Direct image along addition. No arbitrary graphs with a different
    -- last row are included in this generating family.
    data Image (x : Row n) : Graph (step n) → Set where
      push : ∀ g → A g → Image x (add g x)

    Branch : Graph n → Row n → Set
    Branch h x = At.states (step n) (Image x) (add h x)

    advanceClosure : ∀ h → At.states n A h → ∀ x → Branch h x
    advanceClosure h closed x (probe p) common =
      closed (probe (next x p)) (λ g a → common (add g x) (push g a))

    -- A single branch can forget distinctions. All branches and the
    -- empty test give exactly the original closure.
    recoverClosure : ∀ h → ((∀ g → A g → Legal r g) → Legal r h) →
      (∀ x → Branch h x) → At.states n A h
    recoverClosure h base branches (probe done) common = base common
    recoverClosure h base branches (probe (next x p)) common = branches x (probe p) lift where
      lift : ∀ k → Image x k → holds k (probe p)
      lift .(add g x) (push g a) = common g a

  -- Close before adding x or only afterwards: the final closures agree.
  module Composition {n} (A : Graph n → Set) (x : Row n) where
    module Raw = Evolution A
    module Closed = Evolution (At.states n A)
    module Child = At (step n)
    late : Incl (Child.states (Raw.Image x)) (Child.states (Closed.Image x))
    late = Child.monotone (Raw.Image x) (Closed.Image x) embedImage where
      embedImage : Incl (Raw.Image x) (Closed.Image x)
      embedImage _ (Raw.push g a) = Closed.push g (At.extend n A g a)
    early : Incl (Child.states (Closed.Image x)) (Child.states (Raw.Image x))
    early k h q test = h q preserve where
      preserve : Child.up (Closed.Image x) q
      preserve _ (Closed.push g a) = Raw.advanceClosure g a x q test

  singleton : ∀ {n} (g h : Graph n) →
    At.states n (λ u → g ≡ u) h → ∀ t (p : Plan n t) → Accept r g p → Accept r h p
  singleton g h closed t p a = closed (probe p) (λ { .g refl → a })
  fromSingle : ∀ {n} (g h : Graph n) →
    (∀ t (p : Plan n t) → Accept r g p → Accept r h p) → At.states n (λ u → g ≡ u) h
  fromSingle g h sub (probe {t} p) common = sub t p (common g refl)
  mutualFuture : ∀ {n} (g h : Graph n) → At.states n (λ u → g ≡ u) h →
    At.states n (λ u → h ≡ u) g → Future r g h
  mutualFuture g h a b t p = both (singleton g h a t p) (singleton h g b t p)
