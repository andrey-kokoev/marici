{-# OPTIONS --safe --cubical #-}
module PGALocalGridEndpointCheck where

open import Agda.Builtin.List
open import Agda.Builtin.Equality
open import Agda.Builtin.Bool using (true)
open import PGAMonotoneGridJourney using (Path; east; north)
open import PGAObservedGrid using (four)
open import PGALocalPathExecution using (Axis; E; N)
open import PGALocalGridFirstPair
import PGALocalGridTriplePaths as T
import PGALocalGridFoldPaths as H
import PGALocalStripCheck as B
module W = F.G.W
open Grid

-- The proof splits by the last constructors of the path. The selector
-- itself recognizes a generated rim on the live operand instead.
stripEast = apply 3 forward E (H.tri N)
stripNorth = apply 3 forward N (H.tri E)
viaRim : Axis → Axis → W.State
viaRim a b = apply 2 forward a (H.base b)
keep8 : ∀ {a b c d e f g h rest} → R.Sub (a ∷ b ∷ c ∷ d ∷ e ∷ f ∷ g ∷ h ∷ []) (a ∷ b ∷ c ∷ d ∷ e ∷ f ∷ g ∷ h ∷ rest)
keep8 = R.keep (R.keep (R.keep (R.keep (R.keep (R.keep (R.keep (R.keep R.nil)))))))

se : Accepted 3 E stripEast four four
Accepted.trace se = K.step (ls+ E refl refl) (K.step (lc+ E refl refl refl) K.end)
Accepted.retained se = keep8
Accepted.colors se x y hx hy rewrite hx | hy = refl
Accepted.audit se = refl
sn : Accepted 3 N stripNorth four four
Accepted.trace sn = K.step (ls+ N refl refl) (K.step (lc+ N refl refl refl) K.end)
Accepted.retained sn = keep8
Accepted.colors sn x y hx hy rewrite hx | hy = refl
Accepted.audit sn = refl
me : (b : Axis) → Accepted 3 E (viaRim N b) four four
Accepted.trace (me E) = K.step (ls+ E refl refl) (K.step (lc+ E refl refl refl) K.end)
Accepted.trace (me N) = K.step (ls+ E refl refl) (K.step (lc+ E refl refl refl) K.end)
Accepted.retained (me E) = keep8
Accepted.retained (me N) = keep8
Accepted.colors (me E) x y hx hy rewrite hx | hy = refl
Accepted.colors (me N) x y hx hy rewrite hx | hy = refl
Accepted.audit (me E) = refl
Accepted.audit (me N) = refl
mn : (b : Axis) → Accepted 3 N (viaRim E b) four four
Accepted.trace (mn E) = K.step (ls+ N refl refl) (K.step (lc+ N refl refl refl) K.end)
Accepted.trace (mn N) = K.step (ls+ N refl refl) (K.step (lc+ N refl refl refl) K.end)
Accepted.retained (mn E) = keep8
Accepted.retained (mn N) = keep8
Accepted.colors (mn E) x y hx hy rewrite hx | hy = refl
Accepted.colors (mn N) x y hx hy rewrite hx | hy = refl
Accepted.audit (mn E) = refl
Accepted.audit (mn N) = refl

peakE : (p : Path 2 3) → Accepted 3 E (up p W.start) four four
peakE (east p) rewrite H.tripleN p = se
peakE (north (east p)) rewrite T.pairN p = me N
peakE (north (north p)) rewrite T.pairE p = me E
peakN : (p : Path 3 2) → Accepted 3 N (up p W.start) four four
peakN (north p) rewrite H.tripleE p = sn
peakN (east (east p)) rewrite T.pairN p = mn N
peakN (east (north p)) rewrite T.pairE p = mn E
record Result (p : Path 3 3) : Set where
  constructor checked
  field
    passes : B.A.check four four (up p W.start) ≡ true
    returns : tour p W.start ≡ W.start
endpoint : (p : Path 3 3) → Result p
Result.passes (endpoint (east p)) = Accepted.audit (peakE p)
Result.passes (endpoint (north p)) = Accepted.audit (peakN p)
Result.returns (endpoint (east p)) rewrite K.exact (Accepted.trace (peakE p)) = H.back34 p
Result.returns (endpoint (north p)) rewrite K.exact (Accepted.trace (peakN p)) = H.back43 p
double : (p q : Path 3 3) → tour q (tour p W.start) ≡ W.start
double p q rewrite Result.returns (endpoint p) = Result.returns (endpoint q)
