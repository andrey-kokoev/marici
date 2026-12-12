{-# OPTIONS --safe --cubical #-}
module PGALocalCycleFold where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Nat using (Nat; zero; suc)
open import PGAAbstractJourney using (Plane; module Walk)
import PGAInheritedRelation as I
open import ReflectedPGACarrier using (and; or)

-- Follow existing edges of the triangle-forbidden color. The first
-- unvisited neighbor in retained order fixes orientation; there is no
-- trial child, backtracking, coordinate table or audit in this walk.
module Fold (π : Plane) where
  open Plane π
  module W = Walk π
  _++_ : List Point → List Point → List Point
  [] ++ ys = ys
  (x ∷ xs) ++ ys = x ∷ (xs ++ ys)
  trail : Nat → I.Evidence → W.Rel → Point → List Point → List Point
  trail zero c e x xs = []
  trail (suc n) c e x xs = scan [] xs where
    scan : List Point → List Point → List Point
    scan _ [] = []
    scan pre (y ∷ ys) with I.sameE (e x y) c
    ... | true = y ∷ trail n c e y (pre ++ ys)
    ... | false = scan (pre ++ (y ∷ [])) ys
  cycleOrder : I.Evidence → W.Rel → List Point → List Point
  cycleOrder c e [] = []
  cycleOrder c e (x ∷ xs) = x ∷ trail (W.length xs) c e x xs
  -- Unfold about the first observed edge. Traverse the reflected row
  -- in reverse so that the two rows form a closed walk.
  row : List Point → List Point
  row (p ∷ q ∷ rs) = go rs [] where
    go : List Point → List Point → List Point
    go [] acc = acc
    go (v ∷ vs) acc = go vs (mirror (join p q) v ∷ acc)
  row _ = []
  -- On an independent triangle, positive gaps on the doubled ring
  -- must avoid adjacency and antipodes. The gaps 2,3,3 do so. Split
  -- the marked side once; split each unmarked side symmetrically twice.
  split : Point → Point → List Point
  split x y = midpoint x m ∷ midpoint m y ∷ [] where m = midpoint x y
  extra : Point → Point → Point → List Point
  extra x y z = midpoint x y ∷ (split y z ++ split z x)
  triangleRing : Point → Point → Point → List Point
  triangleRing x y z = x ∷ midpoint x y ∷ y ∷ (split y z ++ (z ∷ split z x))
  half : Nat → Nat
  half (suc (suc n)) = suc (half n)
  half _ = zero
  drop : Nat → List Point → List Point
  drop (suc k) (x ∷ xs) = drop k xs
  drop _ xs = xs
  opposed : List Point → List Point → Point → Point → Bool
  opposed (x ∷ xs) (y ∷ ys) u v = or (W.pair x y u v) (opposed xs ys u v)
  opposed _ _ _ _ = false
  links : List Point → Point → Point → Bool
  links [] u v = false
  links xs@(x ∷ rest) u v = or (W.adjacent x (rest ++ (x ∷ [])) u v) (opposed xs (drop (half (W.length xs)) xs) u v)
  relation : List Point → List Point → W.Rel → I.Evidence → W.Rel
  relation old ring e c u v with W.G.has old u | W.G.has old v
  ... | true | true = e u v
  ... | _ | _ with same u v | and (W.G.has ring u) (W.G.has ring v)
  ...   | false | true with links ring u v
  ...     | true = c
  ...     | false = W.flip c
  relation old ring e c u v | _ | _ | _ | _ = I.missing
