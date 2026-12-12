{-# OPTIONS --safe --cubical #-}
module PGALocalGridComplete where

open import Agda.Builtin.Equality
open import Agda.Builtin.Nat using (suc)
open import PGAMonotoneGridJourney using (Path; start; east; north)
open import PGALocalPathExecution using (Bound; b0; b1; b2; b3; level; E; N)
open import PGAObservedGrid using (one; Level)
open import PGALocalGridFirstPair
import PGALocalGridStripClosure as S
import PGALocalGridPairPaths as Pairs
import PGALocalGridTriplePaths as Triples
import PGALocalGridMixedPaths as Mixed
import PGALocalGridFoldPaths as Fold
import PGALocalGridEndpointCheck as Top
module W = F.G.W
open Grid

emptyE : (l : Level) → Accepted 0 E W.start l one
Accepted.trace (emptyE _) = K.end
Accepted.retained (emptyE _) = R.nil
Accepted.colors (emptyE _) _ _ ()
Accepted.audit (emptyE PGAObservedGrid.one) = refl
Accepted.audit (emptyE PGAObservedGrid.two) = refl
Accepted.audit (emptyE PGAObservedGrid.three) = refl
Accepted.audit (emptyE PGAObservedGrid.four) = refl
emptyN : (l : Level) → Accepted 0 N W.start one l
Accepted.trace (emptyN _) = K.end
Accepted.retained (emptyN _) = R.nil
Accepted.colors (emptyN _) _ _ ()
Accepted.audit (emptyN PGAObservedGrid.one) = refl
Accepted.audit (emptyN PGAObservedGrid.two) = refl
Accepted.audit (emptyN PGAObservedGrid.three) = refl
Accepted.audit (emptyN PGAObservedGrid.four) = refl

certE : ∀ {i j} (bi : Bound (suc i)) (bj : Bound j) (p : Path i j) → Accepted j E (up p W.start) (level bi) (level bj)
certE bi b0 p rewrite S.south-up p = emptyE (level bi)
certE b1 b1 (north start) = Pairs.seedE
certE b1 b2 (north (north start)) = Pairs.fromWest
certE b1 b3 (north (north (north start))) = Triples.sideN
certE b2 b1 = arriveE
certE b2 b2 = Mixed.enterE
certE b2 b3 = Fold.fromTripleE
certE b3 b1 = Triples.nextE
certE b3 b2 = Fold.fromMixedE
certE b3 b3 = Top.peakE
certN : ∀ {i j} (bi : Bound i) (bj : Bound (suc j)) (p : Path i j) → Accepted i N (up p W.start) (level bi) (level bj)
certN b0 bj p rewrite S.west-up p = emptyN (level bj)
certN b1 b1 (east start) = Pairs.seedN
certN b2 b1 (east (east start)) = Pairs.fromSouth
certN b3 b1 (east (east (east start))) = Triples.sideE
certN b1 b2 = arriveN
certN b2 b2 = Mixed.enterN
certN b3 b2 = Fold.fromTripleN
certN b1 b3 = Triples.nextN
certN b2 b3 = Fold.fromMixedN
certN b3 b3 = Top.peakN
open import PGALocalGridNamedPeak public using (namedE; namedN)
module Checked = Grid.Proof certE certN
open Checked public using (once; peak; double)
