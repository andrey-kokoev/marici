{-# OPTIONS --safe --cubical #-}
module PGALocalGridMixedPaths where

-- Regression at the formerly stalled move. Check both last axes for
-- all actual prefixes, including those entered directly from a boundary.
open import Agda.Builtin.Equality
open import Agda.Builtin.Bool using (true)
open import PGAMonotoneGridJourney using (Path; east; north)
open import PGAObservedGrid using (three)
open import PGALocalPathExecution using (E; N)
open import PGALocalGridFirstPair
import PGALocalGridTriplePaths as Strip
import PGALocalGridPairPaths as Pair
import PGALocalStripCheck as B
import PGALocalFirstPair as Color
module W = F.G.W
open Grid

crossE : Accepted 2 E (run (ink N) s₂) three three
Accepted.trace crossE = K.step capOK (K.step (rimOK {c = Color.forced N} refl) K.end)
Accepted.retained crossE = R.keep (R.keep R.nil)
Accepted.colors crossE x y hx hy rewrite hx | hy = refl
Accepted.audit crossE = refl
crossN : Accepted 2 N (run (ink E) s₂) three three
Accepted.trace crossN = K.step capOK (K.step (rimOK {c = Color.forced E} refl) K.end)
Accepted.retained crossN = R.keep (R.keep R.nil)
Accepted.colors crossN x y hx hy rewrite hx | hy = refl
Accepted.audit crossN = refl
enterE : (p : Path 1 2) → Accepted 2 E (up p W.start) three three
enterE p rewrite Strip.pairN p = crossE
enterN : (p : Path 2 1) → Accepted 2 N (up p W.start) three three
enterN p rewrite Strip.pairE p = crossN
mixed : (p : Path 2 2) → B.A.check three three (up p W.start) ≡ true
mixed (east p) = Accepted.audit (enterE p)
mixed (north p) = Accepted.audit (enterN p)
backMixed : (p : Path 2 2) → tour p W.start ≡ W.start
backMixed (east p) rewrite K.exact (Accepted.trace (enterE p)) = Pair.backN p
backMixed (north p) rewrite K.exact (Accepted.trace (enterN p)) = Pair.backE p
