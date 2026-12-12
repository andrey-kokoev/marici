{-# OPTIONS --safe --cubical #-}
module PGALocalGridPairPaths where

open import Agda.Builtin.Equality
open import Agda.Builtin.Bool using (true)
open import PGAMonotoneGridJourney using (Path; start; east; north)
open import PGAObservedGrid using (two; three)
open import PGALocalGridFirstPair
open import PGALocalPathExecution using (E; N)
import PGALocalStripCheck as B
module W = F.G.W
open Grid

-- The entire parent (including its function) is the live empty state on
-- these boundary prefixes. Pull reads the marked pair and reverse axis.
fromWest : Accepted 2 E (up (north (north start)) W.start) two three
Accepted.trace fromWest = K.step (site F.G.empty) (K.step (site F.G.single) (K.step m+ (K.step (c+ N) K.end)))
Accepted.retained fromWest = R.nil
Accepted.colors fromWest _ _ ()
Accepted.audit fromWest = refl
fromSouth : Accepted 2 N (up (east (east start)) W.start) three two
Accepted.trace fromSouth = K.step (site F.G.empty) (K.step (site F.G.single) (K.step m+ (K.step (c+ E) K.end)))
Accepted.retained fromSouth = R.nil
Accepted.colors fromSouth _ _ ()
Accepted.audit fromSouth = refl

smallN : (p : Path 1 2) → B.A.check two three (up p W.start) ≡ true
smallN (north p) = Accepted.audit (arriveN p)
smallN (east (north (north start))) = Accepted.audit fromWest
smallE : (p : Path 2 1) → B.A.check three two (up p W.start) ≡ true
smallE (east p) = Accepted.audit (arriveE p)
smallE (north (east (east start))) = Accepted.audit fromSouth

seedE : Accepted 1 E (up (north start) W.start) two two
Accepted.trace seedE = K.step (site F.G.empty) K.end
Accepted.retained seedE = R.nil
Accepted.colors seedE _ _ ()
Accepted.audit seedE = refl
seedN : Accepted 1 N (up (east start) W.start) two two
Accepted.trace seedN = K.step (site F.G.empty) K.end
Accepted.retained seedN = R.nil
Accepted.colors seedN _ _ ()
Accepted.audit seedN = refl
single-tour : (p : Path 1 1) → tour p W.start ≡ W.start
single-tour (east (north start)) = K.exact (Accepted.trace seedE)
single-tour (north (east start)) = K.exact (Accepted.trace seedN)
backN : (p : Path 1 2) → tour p W.start ≡ W.start
backN (east (north (north start))) = K.exact (Accepted.trace fromWest)
backN (north p) rewrite returnN p = single-tour p
backE : (p : Path 2 1) → tour p W.start ≡ W.start
backE (north (east (east start))) = K.exact (Accepted.trace fromSouth)
backE (east p) rewrite returnE p = single-tour p
