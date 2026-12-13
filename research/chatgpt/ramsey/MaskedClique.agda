{-# OPTIONS --cubical --safe #-}
module MaskedClique where

open import Forecast
open import ContactPolarity using (module Futures; probe)
open Both

module Analysis (r : Rule) where
  module F = Futures r

  -- A demand says which old clique would complete a prohibited clique.
  -- Pull it back through a row by skipping or using the new site.
  data Demand {n : Shape} : ∀ {t} → Plan n t → Color → Shape → (Site n → Set) → Set₁ where
    root : ∀ c → Demand done c (step (boundary r c)) All
    skip : ∀ {t c s} (x : Row n) {p : Plan (step n) t} {P} →
      Demand p c s P → Demand (next x p) c s (λ i → P (old i))
    use : ∀ {t c s} (x : Row n) {p : Plan (step n) t} {P} →
      Demand p c (step s) P → P apex →
      Demand (next x p) c s (λ i → Both (P (old i)) (same c (x i)))

  conflict : ∀ {n t c s P} (g : Graph n) {p : Plan n t} → Demand p c s P →
    Accept r g p → Not (Clique s P (Edge g c))
  conflict g (root c) a q = a c q
  conflict g (skip {c = c} {s} x {P = P} d) a q = conflict (add g x) d a
    (liftClique {R = Edge g c} {S = Edge (add g x) c} old (λ i j e → e)
      s {λ i → P (old i)} {P} (λ i v → v) q)
  conflict g (use {c = c} {s} x {P = P} d v) a q = conflict (add g x) d a
    (pick apex (both v (liftClique {R = Edge g c} {S = Edge (add g x) c}
      old (λ i j e → e) s {λ i → Both (P (old i)) (same c (x i))}
      {λ i → Both (P i) (Edge (add g x) c apex i)} (λ i u → u) q)))

  Clear : ∀ {n t} → Graph n → Plan n t → Set₁
  Clear g p = ∀ c s P → Demand p c s P → Not (Clique s P (Edge g c))

  complete : ∀ {n t} (g : Graph n) (p : Plan n t) → Clear g p → Accept r g p
  complete g done clear c = clear c _ All (root c)
  complete g (next x p) clear = complete (add g x) p child where
    child : Clear (add g x) p
    child c end P d q = clear c end _ (skip x d) unit
    child c (step s) P d q with Insert.split (Edge g c) (λ i → same c (x i)) s P q
    ... | Insert.left a = clear c (step s) _ (skip x d) a
    ... | Insert.right (both v a) = clear c s _ (use x d v) a

  -- Record every clique absence required by at least one common plan.
  data Exposed {n} (A : Graph n → Set) (c : Color) (s : Shape) (P : Site n → Set) : Set₁ where
    expose : ∀ {t} (p : Plan n t) → (∀ g → A g → Accept r g p) →
      Demand p c s P → Exposed A c s P

  Respects : ∀ {n} → (Graph n → Set) → Graph n → Set₁
  Respects A h = ∀ c s P → Exposed A c s P → Not (Clique s P (Edge h c))

  necessaryAbsence : ∀ {n} A (h : Graph n) → F.At.states n A h → Respects A h
  necessaryAbsence A h member c s P (expose p common d) = conflict h d (member (probe p) common)

  sufficientAbsence : ∀ {n} A (h : Graph n) → Respects A h → F.At.states n A h
  sufficientAbsence A h safe (probe p) common = complete h p
    (λ c s P d → safe c s P (expose p common d))
