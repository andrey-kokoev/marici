{-# OPTIONS --safe --cubical #-}
module PGALocalFrontExecutionCheck where

open import Agda.Builtin.Equality
open import Agda.Builtin.Bool
open import PGAMonotoneGridJourney using (Path; start; east; north)
open import PGALocalFrontExecution
import PGAObservedGrid as Audit
import PGAInheritedRelation as I
import PGAFrameAscentCheck as Ref
module A = Audit.Test Ref.chart
module W = L.W

first-return : (p : Path 1 1) → tour p W.start ≡ W.start
first-return (east (north start)) = refl
first-return (north (east start)) = refl
first-cutE : L.pull L.E (up (east (north start)) W.start) ≡ up (north start) W.start
first-cutE = refl
first-cutN : L.pull L.N (up (north (east start)) W.start) ≡ up (east start) W.start
first-cutN = refl

-- No bound is passed to a move. The result below is not used for selection.
route = north (north (north (east (east (east start)))))
route-size : W.length (W.State.sites (up route W.start)) ≡ 15
route-size = refl
route-fails : A.check Audit.four Audit.four (up route W.start) ≡ false
route-fails = refl

-- Fail independently of the length comparison. The parallelism color
-- already has a forbidden complete subgraph in the retained support.
red-four : let child = up route W.start in A.clique 4 I.yes (W.State.obs child) (W.State.sites child) ≡ true
red-four = refl
