{-# OPTIONS --safe --cubical #-}
module PGALocalGridFoldPaths where

open import Agda.Builtin.Equality
open import Agda.Builtin.Bool using (true)
import PGALocalGridMixedPaths as Mixed
import PGALocalStripCheck as B
open import PGAMonotoneGridJourney using (Path; start; east; north)
open import PGAObservedGrid using (three; four)
open import PGALocalPathExecution using (Axis; E; N)
import PGALocalFirstPair as C
import PGAMarkedReflection as M
import PGALocalGridTriplePaths as T
open import PGALocalGridFirstPair
module W = F.G.W
open Grid
base : Axis → W.State
base a = foldBase M.p M.q (C.forced a)

-- Two possible orientations of the mixed rim, not a fixed source graph.
checkE : (b : Axis) → Accepted 2 E (base b) four three
Accepted.trace (checkE E) = K.step (fo+ {c = C.forced E} E) (K.step (fc+ {c = C.forced E} E refl) K.end)
Accepted.trace (checkE N) = K.step (fo+ {c = C.forced N} E) (K.step (fc+ {c = C.forced N} E refl) K.end)
Accepted.retained (checkE E) = R.keep (R.keep (R.keep (R.keep (R.keep R.nil))))
Accepted.retained (checkE N) = R.keep (R.keep (R.keep (R.keep (R.keep R.nil))))
Accepted.colors (checkE E) u v hu hv rewrite hu | hv = refl
Accepted.colors (checkE N) u v hu hv rewrite hu | hv = refl
Accepted.audit (checkE E) = refl
Accepted.audit (checkE N) = refl
checkN : (b : Axis) → Accepted 2 N (base b) three four
Accepted.trace (checkN E) = K.step (fo+ {c = C.forced E} N) (K.step (fc+ {c = C.forced E} N refl) K.end)
Accepted.trace (checkN N) = K.step (fo+ {c = C.forced N} N) (K.step (fc+ {c = C.forced N} N refl) K.end)
Accepted.retained (checkN E) = R.keep (R.keep (R.keep (R.keep (R.keep R.nil))))
Accepted.retained (checkN N) = R.keep (R.keep (R.keep (R.keep (R.keep R.nil))))
Accepted.colors (checkN E) u v hu hv rewrite hu | hv = refl
Accepted.colors (checkN N) u v hu hv rewrite hu | hv = refl
Accepted.audit (checkN E) = refl
Accepted.audit (checkN N) = refl
fromMixedE : (p : Path 2 2) → Accepted 2 E (up p W.start) four three
fromMixedE (east p) rewrite T.pairN p = checkE N
fromMixedE (north p) rewrite T.pairE p = checkE E
fromMixedN : (p : Path 2 2) → Accepted 2 N (up p W.start) three four
fromMixedN (east p) rewrite T.pairN p = checkN N
fromMixedN (north p) rewrite T.pairE p = checkN E

tri : Axis → W.State
tri b = run spread (run bend (run (ink b) s₂))
tripleE : (p : Path 3 1) → up p W.start ≡ tri E
tripleE (east p) rewrite T.pairE p = refl
tripleE (north (east (east (east start)))) = refl
tripleN : (p : Path 1 3) → up p W.start ≡ tri N
tripleN (north p) rewrite T.pairN p = refl
tripleN (east (north (north (north start)))) = refl
sidesE : Accepted 3 E (tri N) three four
Accepted.trace sidesE = K.step side+ (K.step (sc+ {c = C.forced N} E refl) K.end)
Accepted.retained sidesE = R.keep (R.keep (R.keep R.nil))
Accepted.colors sidesE u v hu hv rewrite hu | hv = refl
Accepted.audit sidesE = refl
sidesN : Accepted 3 N (tri E) four three
Accepted.trace sidesN = K.step side+ (K.step (sc+ {c = C.forced E} N refl) K.end)
Accepted.retained sidesN = R.keep (R.keep (R.keep R.nil))
Accepted.colors sidesN u v hu hv rewrite hu | hv = refl
Accepted.audit sidesN = refl
fromTripleE : (p : Path 1 3) → Accepted 3 E (up p W.start) three four
fromTripleE p rewrite tripleN p = sidesE
fromTripleN : (p : Path 3 1) → Accepted 3 N (up p W.start) four three
fromTripleN p rewrite tripleE p = sidesN

audit34 : (p : Path 2 3) → B.A.check three four (up p W.start) ≡ true
audit34 (east p) = Accepted.audit (fromTripleE p)
audit34 (north p) = Accepted.audit (fromMixedN p)
audit43 : (p : Path 3 2) → B.A.check four three (up p W.start) ≡ true
audit43 (east p) = Accepted.audit (fromMixedE p)
audit43 (north p) = Accepted.audit (fromTripleN p)
back34 : (p : Path 2 3) → tour p W.start ≡ W.start
back34 (east p) rewrite K.exact (Accepted.trace (fromTripleE p)) = T.backN p
back34 (north p) rewrite K.exact (Accepted.trace (fromMixedN p)) = Mixed.backMixed p
back43 : (p : Path 3 2) → tour p W.start ≡ W.start
back43 (east p) rewrite K.exact (Accepted.trace (fromMixedE p)) = Mixed.backMixed p
back43 (north p) rewrite K.exact (Accepted.trace (fromTripleN p)) = T.backE p
