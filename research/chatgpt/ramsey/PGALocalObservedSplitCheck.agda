{-# OPTIONS --safe --cubical #-}
module PGALocalObservedSplitCheck where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import Agda.Builtin.Equality
open import PGAMonotoneGridJourney using (Path)
open import PGALocalPathExecution using (E; N)
open import PGALocalGridFirstPair using (module Grid; run; ink; s₂; pair)
import PGALocalGridTriplePaths as Strip
open import PGAAbstractJourney using (Plane)
import PGALocalObservedSplit as S
import PGAFrameAscentCheck as Ref
import PGAMarkedReflection as M
import PGAInheritedRelation as I
module B = S.Split Ref.chart
module W = B.W

-- Test independently sampled observations, rather than feeding the output
-- of bend directly to unbend. On a single split there are no nonincident
-- new pairs whose color would have to be specified by a further rule.
z = Plane.turn Ref.chart true (Plane.midpoint Ref.chart M.p M.q) M.p
childObs : W.Rel
childObs u v with W.pair M.p z u v | W.pair z M.q u v
... | true | _ = I.yes
... | _ | true = I.no
... | _ | _ = W.State.obs (run (ink E) s₂) u v
splitE : B.extend true (run (ink E) s₂) ≡ just (M.p ∷ z ∷ M.q ∷ [])
splitE = refl
readChild : B.scan true childObs M.p (z ∷ M.q ∷ []) ≡ just (B.to true z ∷ B.to false M.q ∷ [])
readChild = refl
readParent : B.unbend (B.to true z ∷ B.to false M.q ∷ []) ≡ B.scan true (W.State.obs (run (ink E) s₂)) M.p (M.q ∷ [])
readParent = refl

-- On the actual strip operands, entering the mixed cell uses the axis
-- opposite to the edge color. The independently fixed law does not fire.
fromN : (p : Path 1 2) → B.extend true (Grid.up p W.start) ≡ just pair
fromN p rewrite Strip.pairN p = refl
fromE : (p : Path 2 1) → B.extend false (Grid.up p W.start) ≡ just pair
fromE p rewrite Strip.pairE p = refl
