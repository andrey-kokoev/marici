{-# OPTIONS --safe --cubical #-}
module PGALocalGridMixedDoubleTrip where

open import Agda.Builtin.Equality
open import PGAMonotoneGridJourney using (Path; north)
open import PGALocalPathExecution using (N; E)
open import PGALocalGridFirstPair using (module F; module Grid; module K; forward; reverse)
import PGALocalGridFoldPaths as Fold
import PGALocalGridEndpointCheck as Peak
module W = F.G.W
open Grid

-- Start at the reached [3,3] state, not at the empty boundary.
to34 to44 trip : W.State → W.State
to34 = apply 2 forward N
to44 = apply 3 forward E
trip s = apply 2 reverse N (apply 3 reverse E (to44 (to34 s)))

at34 : (p : Path 2 2) → let s = up p W.start in
  apply 3 reverse E (to44 (to34 s)) ≡ to34 s
at34 p = K.exact (Accepted.trace (Peak.peakE (north p)))

once33 : (p : Path 2 2) → trip (up p W.start) ≡ up p W.start
once33 p rewrite at34 p = K.exact (Accepted.trace (Fold.fromMixedN p))

-- The second trip consumes the first trip's output. No reset.
double33 : (p : Path 2 2) → trip (trip (up p W.start)) ≡ up p W.start
double33 p rewrite once33 p = once33 p
