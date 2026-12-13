{-# OPTIONS --cubical --safe #-}
module SignedRecovery where

open import Forecast
open import MaskedClique using (module Analysis)
open Both

module Tests (r : Rule) where
  open Analysis r

  -- A failed plan must have an explanation in the candidate parent.
  -- The candidate need not use the same explanation as the reference.
  data Block {n t} (h : Graph n) (p : Plan n t) : Set₁ where
    hit : ∀ {c s P} → Demand p c s P → Clique s P (Edge h c) → Block h p

  excludes : ∀ {n t} (h : Graph n) (p : Plan n t) → Block h p → Not (Accept r h p)
  excludes h p (hit d q) a = conflict h d a q

  pull : ∀ {n t} (h : Graph n) x (p : Plan (step n) t) →
    Block (add h x) p → Block h (next x p)
  pull h x p (hit {s = end} d q) = hit (skip x d) unit
  pull h x p (hit {c} {step s} {P} d q) with
    Insert.split (Edge h c) (λ i → same c (x i)) s P q
  ... | Insert.left a = hit (skip x d) a
  ... | Insert.right (both v a) = hit (use x d v) a

  data Result {n t} (h : Graph n) (p : Plan n t) : Set₁ where
    passes : Accept r h p → Result h p
    fails : Block h p → Result h p

  decide : ∀ {n t} (h : Graph n) (p : Plan n t) → Result h p
  decide h done with cliqueDec h Y (step (boundary r Y)) All (λ _ → yes unit)
                   | cliqueDec h N (step (boundary r N)) All (λ _ → yes unit)
  ... | yes q | _ = fails (hit (root Y) q)
  ... | no _ | yes q = fails (hit (root N) q)
  ... | no y | no n = passes (λ { Y → y ; N → n })
  decide h (next x p) with decide (add h x) p
  ... | passes a = passes a
  ... | fails b = fails (pull h x p b)

  Positive : ∀ {n} → Graph n → Graph n → Set₁
  Positive {n} g h = ∀ t (p : Plan n t) → Accept r g p → Clear h p
  Negative : ∀ {n} → Graph n → Graph n → Set₁
  Negative {n} g h = ∀ t (p : Plan n t) → Block g p → Block h p

  preserve : ∀ {n} (g h : Graph n) → Future r g h → Positive g h
  preserve g h eq t p a c s P d = conflict h d (fst (eq t p) a)
  explain : ∀ {n} (g h : Graph n) → Future r g h → Negative g h
  explain g h eq t p block with decide h p
  ... | fails b = b
  ... | passes a with excludes g p block (snd (eq t p) a)
  ...   | ()

  exact : ∀ {n} (g h : Graph n) → Positive g h → Negative g h → Future r g h
  exact g h pos neg t p = both (λ a → complete h p (pos t p a)) reverseTest where
    reverseTest : Accept r h p → Accept r g p
    reverseTest a with decide g p
    ... | passes b = b
    ... | fails b with excludes h p (neg t p b) a
    ...   | ()
