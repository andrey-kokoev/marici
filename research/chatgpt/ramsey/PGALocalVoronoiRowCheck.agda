{-# OPTIONS --safe --cubical #-}
module PGALocalVoronoiRowCheck where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import Agda.Builtin.Equality
open import Agda.Builtin.Nat using (Nat)
open import PGAMonotoneGridJourney using (Path)
open import PGALocalPathExecution using (Axis; E; N)
open import PGALocalGridFirstPair using (module Grid; run; ink; s₂; pair)
import PGALocalGridTriplePaths as Strip
import PGALocalVoronoiRow as V
import PGALocalStripCheck as Base
import PGALocalFirstPair as C
import PGAFrameAscentCheck as Ref
import PGAMarkedReflection as M
import PGAObservedGrid as Audit
module R = V.Row Ref.chart M.p M.q
module W = R.W
module A = Audit.Test Ref.chart
mixed : Maybe W.State → Bool
mixed nothing = false
mixed (just s) = A.check Audit.three Audit.three s
fromN : (p : Path 1 2) → mixed (R.push true (Grid.up p W.start)) ≡ true
fromN p rewrite Strip.pairN p = refl
fromE : (p : Path 2 1) → mixed (R.push false (Grid.up p W.start)) ≡ true
fromE p rewrite Strip.pairE p = refl
next : Bool → Maybe W.State → Maybe W.State
next a nothing = nothing
next a (just s) = R.push a s
size : Maybe W.State → Nat
size nothing = 0
size (just s) = W.length (W.State.sites s)
repeated : size (next true (R.push false (run (ink E) s₂))) ≡ 17
repeated = refl

blankObs : ∀ a → R.O.BlankOutside pair (Base.L.observe pair (C.forced a))
blankObs a u v with M.same u v
... | true = λ _ → refl
... | false with W.G.has pair u
...   | false = λ _ → refl
...   | true with W.G.has pair v
...     | false = λ _ → refl
...     | true = λ ()
blankOff : (a : Axis) → R.O.BlankOutside pair (W.State.obs (run (ink a) s₂))
blankOff a u v with W.G.has (M.p ∷ []) u | W.G.has (M.p ∷ []) v
... | true | true = λ _ → refl
... | true | false = blankObs a u v
... | false | _ = blankObs a u v

dropRow : Maybe W.State → Maybe W.State
dropRow nothing = nothing
dropRow (just s) = just (R.pull s)
restorePair : ∀ a c xs → R.O.erase pair (R.paint c pair xs (W.State.obs (run (ink a) s₂))) ≡ W.State.obs (run (ink a) s₂)
restorePair a c xs = R.O.restore pair _ _ (blankOff a) (R.kept c pair xs _)
cutE : dropRow (R.push true (run (ink N) s₂)) ≡ just (run (ink N) s₂)
cutE rewrite restorePair N false (M.p ∷ R.samples false M.p M.q []) = refl
cutN : dropRow (R.push false (run (ink E) s₂)) ≡ just (run (ink E) s₂)
cutN rewrite restorePair E true (M.p ∷ R.samples false M.p M.q []) = refl
returnFromN : (p : Path 1 2) → dropRow (R.push true (Grid.up p W.start)) ≡ just (Grid.up p W.start)
returnFromN p rewrite Strip.pairN p = cutE
returnFromE : (p : Path 2 1) → dropRow (R.push false (Grid.up p W.start)) ≡ just (Grid.up p W.start)
returnFromE p rewrite Strip.pairE p = cutN
fourThree : Maybe W.State → Bool
fourThree nothing = false
fourThree (just s) = A.check Audit.four Audit.three s
next-fails : fourThree (next true (R.push false (run (ink E) s₂))) ≡ false
next-fails = refl
