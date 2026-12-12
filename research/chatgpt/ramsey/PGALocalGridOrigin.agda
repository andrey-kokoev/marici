{-# OPTIONS --safe --cubical #-}
module PGALocalGridOrigin where

open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import PGAMonotoneGridJourney using (Path; start; east; north)
open import PGAObservedGrid using (one; two)
import PGALocalPathExecution as X
import PGAFrameAscentCheck as Ref
import PGAMarkedReflection as M

-- Only admission through the first singleton is claimed here. Seed and
-- unseed run on the live state, not on the prefix or the destination cell.
module R = X.Run Ref.chart M.p M.q
open R.G
forward reverse : R.Scripts
forward _ _ = seed ∷ []
reverse _ _ = unseed ∷ []
module Grid = R.With forward reverse
open Grid

boundaryE : Accepted 0 X.E W.start two one
boundaryN : Accepted 0 X.N W.start one two
singletonE : Accepted 1 X.E (up (north start) W.start) two two
singletonN : Accepted 1 X.N (up (east start) W.start) two two
Accepted.trace boundaryE = end
Accepted.retained boundaryE = R.nil
Accepted.colors boundaryE _ _ ()
Accepted.audit boundaryE = refl
Accepted.trace boundaryN = end
Accepted.retained boundaryN = R.nil
Accepted.colors boundaryN _ _ ()
Accepted.audit boundaryN = refl
Accepted.trace singletonE = step empty end
Accepted.retained singletonE = R.nil
Accepted.colors singletonE _ _ ()
Accepted.audit singletonE = refl
Accepted.trace singletonN = step empty end
Accepted.retained singletonN = R.nil
Accepted.colors singletonN _ _ ()
Accepted.audit singletonN = refl

incoming : (p : Path 1 1) → up p W.start ≡ W.state W.bare (M.p ∷ []) W.blank
incoming (east (north start)) = refl
incoming (north (east start)) = refl
returns : (p : Path 1 1) → tour p W.start ≡ W.start
returns (east (north start)) = exact (Accepted.trace singletonE)
returns (north (east start)) = exact (Accepted.trace singletonN)
