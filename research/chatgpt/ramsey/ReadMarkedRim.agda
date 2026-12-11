{-# OPTIONS --cubical --safe #-}
module ReadMarkedRim where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Equality
import PairForwardSeed as P
import ConeHistoryEight as H
import CompletedPivotFrame as F
import MarkedRimPanel as M
import SharedBoundaryFill as U
import BirthMarkedSpokeMatching as B
open import PentagonForwardMark using (Walk; square; north)
open import PathHubBankObstruction using (same; all)
open import SewnCornerSpoke using (not)
open H using (Vertex; c; s)

-- Read a directed cycle from one marked edge, not a successor table.
-- The list bounds a full turn by the carrier itself; no target size.
module Read {X : Set} (eq bank : X → X → Bool) (every : (X → Bool) → Bool)
            (sites : List X) (root tip : X) where
  module Shape = U.Fill eq bank every (λ x → x)
  rim : X → X → Bool
  rim x y = P.and (bank x y) (not (Shape.fork x y))
  -- Ignore ambiguous continuations; do not resolve ties by list order.
  data Pick : Set where none many : Pick ; one : X → Pick
  insert : X → Pick → Pick
  insert x none = one x
  insert _ _ = many
  find : (X → Bool) → List X → Pick
  find f [] = none
  find f (x ∷ xs) with f x
  ... | false = find f xs
  ... | true = insert x (find f xs)
  walk : List X → X → X → X → X
  walk [] _ _ x = x
  walk (_ ∷ fuel) a b x with eq a x
  ... | true = b
  ... | false with find (λ z → P.and (rim b z) (not (eq z a))) sites
  ...   | one z = walk fuel b z x
  ...   | _ = x
  step : X → X
  step x with rim root tip
  ... | false = x
  ... | true = walk sites root tip x
  module Output = U.Fill eq bank every step

module Pair = Read P.same U.pairBank U.ends (P.left ∷ P.right ∷ []) P.left P.right
stalled : ∀ i → Pair.step i ≡ i
stalled i = refl

-- Prepare the larger bank from the old walk's birth flags. H.red is the
-- previous corner/spoke incidence, not an edge read from the sewn panel.
module FromWalk {X : Set} (p : Walk X) where
  added : Vertex → Vertex → Bool
  added (s i) (s j) = B.join (square p) north i j
  added _ _ = false
  bank : Vertex → Vertex → Bool
  bank x y = P.or (H.red x y) (added x y)
  module Prepared = Read same bank all H.vertices (c north) (s north)
  bankAgrees : all (λ x → all (λ y → P.iff (bank x y) (F.completed x y))) ≡ true
  bankAgrees = refl
  walkAgrees : all (λ x → same (Prepared.step x) (M.step x)) ≡ true
  walkAgrees = refl
