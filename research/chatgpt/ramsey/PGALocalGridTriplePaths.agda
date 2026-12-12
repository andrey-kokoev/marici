{-# OPTIONS --safe --cubical #-}
module PGALocalGridTriplePaths where

open import Agda.Builtin.Equality
open import Agda.Builtin.Bool using (true)
open import PGAMonotoneGridJourney using (Path; start; east; north)
open import PGAObservedGrid using (two; four)
open import PGALocalPathExecution using (E; N)
open import PGALocalGridFirstPair
import PGALocalGridPairPaths as P2
import PGALocalStripCheck as B
module W = F.G.W
open Grid

pairN : (p : Path 1 2) → up p W.start ≡ run (ink N) s₂
pairN (east (north (north start))) = refl
pairN (north p) rewrite incoming p = refl
pairE : (p : Path 2 1) → up p W.start ≡ run (ink E) s₂
pairE (north (east (east start))) = refl
pairE (east p) rewrite incoming p = refl

longN : Accepted 1 N (run (ink N) s₂) two four
Accepted.trace longN = K.step (b+ N) (K.step (s+ N) K.end)
Accepted.retained longN = R.keep (R.keep R.nil)
Accepted.colors longN x y hx hy rewrite hx | hy = refl
Accepted.audit longN = refl
longE : Accepted 1 E (run (ink E) s₂) four two
Accepted.trace longE = K.step (b+ E) (K.step (s+ E) K.end)
Accepted.retained longE = R.keep (R.keep R.nil)
Accepted.colors longE x y hx hy rewrite hx | hy = refl
Accepted.audit longE = refl

sideN : Accepted 3 E (up (north (north (north start))) W.start) two four
Accepted.trace sideN = K.step (site F.G.empty) (K.step (site F.G.single) (K.step m+ (K.step (c+ N) (K.step (b+ N) (K.step (s+ N) K.end)))))
Accepted.retained sideN = R.nil
Accepted.colors sideN _ _ ()
Accepted.audit sideN = refl
sideE : Accepted 3 N (up (east (east (east start))) W.start) four two
Accepted.trace sideE = K.step (site F.G.empty) (K.step (site F.G.single) (K.step m+ (K.step (c+ E) (K.step (b+ E) (K.step (s+ E) K.end)))))
Accepted.retained sideE = R.nil
Accepted.colors sideE _ _ ()
Accepted.audit sideE = refl

nextN : (p : Path 1 2) → Accepted 1 N (up p W.start) two four
nextN p rewrite pairN p = longN
nextE : (p : Path 2 1) → Accepted 1 E (up p W.start) four two
nextE p rewrite pairE p = longE

auditN : (p : Path 1 3) → B.A.check two four (up p W.start) ≡ true
auditN (north p) = Accepted.audit (nextN p)
auditN (east (north (north (north start)))) = Accepted.audit sideN
auditE : (p : Path 3 1) → B.A.check four two (up p W.start) ≡ true
auditE (east p) = Accepted.audit (nextE p)
auditE (north (east (east (east start)))) = Accepted.audit sideE
backN : (p : Path 1 3) → tour p W.start ≡ W.start
backN (north p) rewrite K.exact (Accepted.trace (nextN p)) = P2.backN p
backN (east (north (north (north start)))) = K.exact (Accepted.trace sideN)
backE : (p : Path 3 1) → tour p W.start ≡ W.start
backE (east p) rewrite K.exact (Accepted.trace (nextE p)) = P2.backE p
backE (north (east (east (east start)))) = K.exact (Accepted.trace sideE)
