{-# OPTIONS --cubical --safe #-}
module MarkedJourneyRejections where

open import BlindMarkedJourney
open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Equality
import OpenedBoundaryBank as O
open import SewnCornerSpoke using (not)

data V : Set where a b c d : V
same : V → V → Bool
same a a = true
same b b = true
same c c = true
same d d = true
same _ _ = false
red : V → V → Bool
red x y = not (same x y)
triangle = graph V same red (a ∷ b ∷ c ∷ []) (arc a b)
redTriangle : backward triangle ≡ invalid
redTriangle = refl
stale = graph V same red (a ∷ b ∷ []) (arc a c)
staleUp : forward stale ≡ invalid
staleUp = refl
staleDown : backward stale ≡ invalid
staleDown = refl
module K = O.Open same red (a ∷ b ∷ c ∷ d ∷ []) a b
ambiguous : K.opened ≡ O.branch
ambiguous = refl
import RetainedEdgeJourney as Journey
k4 = graph V same red (a ∷ b ∷ c ∷ d ∷ []) (arc a b)
branchIsNotStop : Journey.up k4 ≡ invalid
branchIsNotStop = refl
closedPeakStops : Journey.up Journey.peak ≡ stop
closedPeakStops = refl
noFuel : K.tailPath [] a b ≡ O.exhausted
noFuel = refl
noPrefix : ∀ x → O.prepend x (O.exhausted {V}) ≡ O.exhausted
noPrefix x = refl

-- Same size and directed birth edge as the true predecessor, but one
-- extra edge. Comparing only sizes or marks would accept this input.
import PairForwardSeed as P
chord : P.Vertex → P.Vertex → Bool
chord i j = P.or (P.edge i j) (P.or (extra i j) (extra j i)) where
  extra : P.Vertex → P.Vertex → Bool
  extra x y = P.and (P.eq (P.position x) P.p0) (P.eq (P.position y) P.p2)
wrongFive = graph P.Vertex (λ i j → P.eq (P.position i) (P.position j)) chord
  (P.at P.p0 ∷ P.at P.p1 ∷ P.at P.p2 ∷ P.at P.p3 ∷ P.at P.p4 ∷ []) (arc (P.at P.p0) (P.at P.p1))
extraChord : backward wrongFive ≡ invalid
extraChord = refl
