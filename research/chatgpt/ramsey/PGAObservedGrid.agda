{-# OPTIONS --safe --cubical #-}
module PGAObservedGrid where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Nat using (Nat; suc; zero; _==_)
open import Agda.Builtin.Equality
open import PGAAbstractJourney using (Plane; module Walk)
import PGAInheritedRelation as I
open import ReflectedPGACarrier using (and; or)
open import PGAPartnerClosure using (not)

-- Absolute indices. Only the 4-by-4 rectangle has specified capacities.
data Level : Set where one two three four : Level
number : Level → Nat
number one = 1
number two = 2
number three = 3
number four = 4
sitesNeeded : Level → Level → Nat
sitesNeeded one _ = 0
sitesNeeded _ one = 0
sitesNeeded two two = 1
sitesNeeded two three = 2
sitesNeeded two four = 3
sitesNeeded three two = 2
sitesNeeded three three = 5
sitesNeeded three four = 8
sitesNeeded four two = 3
sitesNeeded four three = 8
sitesNeeded four four = 17

module Test (π : Plane) where
  module W = Walk π
  open Plane π using (Point; same)
  open W.State
  all : (Point → Bool) → List Point → Bool
  all f [] = true
  all f (x ∷ xs) = and (f x) (all f xs)
  -- Inspect each unordered pair once. Require distinct points, one color,
  -- and agreement in both directions. The diagonal must have no evidence.
  graph : W.Rel → List Point → Bool
  graph e [] = true
  graph e (x ∷ xs) = and (I.sameE (e x x) I.missing) (and (all pair xs) (graph e xs)) where
    pair : Point → Bool
    pair y = and (not (same x y)) (and (or (I.sameE (e x y) I.yes) (I.sameE (e x y) I.no)) (I.sameE (e x y) (e y x)))
  vertices : (Point → Bool) → List Point → List Point
  vertices f [] = []
  vertices f (x ∷ xs) with f x
  ... | true = x ∷ vertices f xs
  ... | false = vertices f xs
  -- Every clique either omits the head, or includes it and uses only
  -- neighbors of its color. The audit does not choose the growth move.
  clique : Nat → I.Evidence → W.Rel → List Point → Bool
  clique zero c e xs = true
  clique (suc k) c e xs = scan xs where
    scan : List Point → Bool
    scan [] = false
    scan (x ∷ ys) = or (clique k c e (vertices (λ y → I.sameE (e x y) c) ys)) (scan ys)
  check : Level → Level → W.State → Bool
  check i j s = and (W.length xs == sitesNeeded i j) (and (graph e xs) (not (or (clique (number i) I.yes e xs) (clique (number j) I.no e xs)))) where
    xs = sites s
    e = obs s
  empty-not-peak : check four four W.start ≡ false
  empty-not-peak = refl
