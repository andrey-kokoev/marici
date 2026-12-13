{-# OPTIONS --cubical --safe #-}
module StableObservation where

open import Agda.Primitive using (Level)
open import Forecast
open import ContactPolarity
open Both

module Completion (r : Rule) where
  module F = Futures r

  -- No closure axioms required: any relation with these two properties
  -- implies membership in the future closure.
  module Bound {ℓ : Level} (D : ∀ n → (Graph n → Set) → Graph n → Set ℓ)
    (emptyTest : ∀ n A h → D n A h → (∀ g → A g → Legal r g) → Legal r h)
    (advance : ∀ n A h → D n A h → ∀ x →
      D (step n) (F.Evolution.Image A x) (add h x)) where

    sound : ∀ {n t} A (h : Graph n) → D n A h → (p : Plan n t) →
      (∀ g → A g → Accept r g p) → Accept r h p
    sound {n} A h d done = emptyTest n A h d
    sound {n} A h d (next x p) common =
      sound (E.Image x) (add h x) (advance n A h d x) p child where
      module E = F.Evolution A
      child : ∀ k → E.Image x k → Accept r k p
      child _ (E.push g a) = common g a

    greatest : ∀ n A h → D n A h → F.At.states n A h
    greatest n A h d (probe p) = sound A h d p

  -- Each clique may have a different witness parent. No assumption that
  -- a single parent contains the complete structure of h.
  Cover : ∀ {n} → (Graph n → Set) → Graph n → Set₁
  Cover {n} A h = ∀ c s (P : Site n → Set) → Clique s P (Edge h c) →
    Pick (Graph n) (λ g → Both (A g) (Clique s P (Edge g c)))

  moveCover : ∀ {n} A (h : Graph n) → Cover A h → ∀ x →
    Cover (F.Evolution.Image A x) (add h x)
  moveCover A h cov x c end P q with cov c end All unit
  ... | pick g (both a _) = pick (add g x) (both (F.Evolution.push {A = A} g a) unit)
  moveCover A h cov x c (step s) P q with
    Insert.split (Edge h c) (λ i → same c (x i)) s P q
  ... | Insert.left oldQ with cov c (step s) (λ i → P (old i)) oldQ
  ...   | pick g (both a clique) = pick (add g x) (both (F.Evolution.push {A = A} g a)
    (liftClique {R = Edge g c} {S = Edge (add g x) c} old (λ i j e → e)
      (step s) {λ i → P (old i)} {P} (λ i v → v) clique))
  moveCover A h cov x c (step s) P q | Insert.right (both v link) with
    cov c s (λ i → Both (P (old i)) (same c (x i))) link
  ... | pick g (both a clique) = pick (add g x) (both (F.Evolution.push {A = A} g a)
    (pick apex (both v (liftClique {R = Edge g c} {S = Edge (add g x) c}
      old (λ i j e → e) s {λ i → Both (P (old i)) (same c (x i))}
      {λ i → Both (P i) (Edge (add g x) c apex i)} (λ i u → u) clique))))

  legalCover : ∀ {n} A (h : Graph n) → Cover A h →
    (∀ g → A g → Legal r g) → Legal r h
  legalCover A h cov common c q with cov c (step (step (step (r c)))) All q
  ... | pick g (both a clique) = common g a c clique

  module Graded = Bound (λ n → Cover {n}) (λ n → legalCover) (λ n → moveCover)
  forecast : ∀ {n} A (h : Graph n) → Cover A h → F.At.states n A h
  forecast {n} = Graded.greatest n
