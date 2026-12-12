{-# OPTIONS --safe --cubical #-}
module PGALocalGridNamedPeak where

-- Specification on named points, independent of the writer's cyclic
-- addresses and its chord search. The ordinary graph audit separately
-- checks symmetry, diagonal entries and distinctness.
open import Agda.Builtin.List
open import Agda.Builtin.Bool
open import Agda.Builtin.Maybe
open import Agda.Builtin.Equality
open import ReflectedPGACarrier using (and)
open import PGAMonotoneGridJourney using (Path; east; north)
open import PGALocalPathExecution using (Axis; E; N)
import PGALocalGridFirstPair as G
import PGALocalGridTriplePaths as T
import PGALocalGridFoldPaths as H
import PGAMarkedReflection as M
import PGAInheritedRelation as I
open G using (module D; module L)
open G.Ring using (root; order)
module W = G.F.G.W
open G.Grid

all : (M.Point → Bool) → List M.Point → Bool
all f [] = true
all f (x ∷ xs) = and (f x) (all f xs)
choose : Bool → I.Evidence → I.Evidence
choose true c = c
choose false c = W.flip c
-- Rotate the old rim to put each vertex at its head once. Check which
-- old sites touch its *own half-turn image* in the old edge color:
-- itself, the next two sites, and the opposite site. Check all other
-- old sites in the opposite color. Do not use the stored fresh order.
rows : List M.Point → List M.Point → M.Point → W.Rel → W.Rel → Bool
rows [] _ _ _ _ = true
rows (_ ∷ fuel) ring@(x ∷ y ∷ z ∷ rs) h old new with D.drop (D.half (W.length ring)) ring
... | opp ∷ _ = and poleRow (and (all contacts ring) (rows fuel ((y ∷ z ∷ rs) D.++ (x ∷ [])) h old new)) where
  img = L.halfTurn h
  c = old x y
  poleRow = and (I.sameE (new h x) c) (I.sameE (new h (img x)) (W.flip c))
  contacts : M.Point → Bool
  contacts u = and (I.sameE (new (img x) u) (choose (W.G.has (x ∷ y ∷ z ∷ opp ∷ []) u) c))
                   (I.sameE (new (img x) (img u)) (W.flip (old x u)))
... | [] = false
rows (_ ∷ _) _ _ _ _ = false
named : Axis → W.State → Bool
named a s with G.view a s
... | just r = rows (order r) (order r) (L.pole (root r) (order r)) (W.State.obs s) (W.State.obs (apply 3 G.forward a s))
... | nothing = false
namedE : (p : Path 2 3) → named E (up p W.start) ≡ true
namedE (east p) rewrite H.tripleN p = refl
namedE (north (east p)) rewrite T.pairN p = refl
namedE (north (north p)) rewrite T.pairE p = refl
namedN : (p : Path 3 2) → named N (up p W.start) ≡ true
namedN (north p) rewrite H.tripleE p = refl
namedN (east (east p)) rewrite T.pairN p = refl
namedN (east (north p)) rewrite T.pairE p = refl
