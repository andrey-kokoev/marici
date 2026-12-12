{-# OPTIONS --safe --cubical #-}
module PGALocalGridOperandChecks where

open import Agda.Builtin.List
open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import PGALocalPathExecution using (E; N)
open import PGALocalGridFirstPair
import PGALocalGridFoldPaths as H
import PGALocalGridEndpointCheck as Top
import PGAMarkedReflection as M
import PGAInheritedRelation as I
module W = F.G.W

-- Keep the size and all observations. Reverse only the mark.
swapped : W.State → W.State
swapped (W.state (W.arc p q) xs e) = W.state (W.arc q p) xs e
swapped s = s
wrongMark : forward E (swapped (H.tri N)) ≡ R.onceOnly []
wrongMark = refl
-- Same directed cut square, but its chords have no observations.
uncolored : W.State → W.State
uncolored (W.state m xs e) = W.state m xs W.blank
wrongRim : forward E (uncolored (H.base N)) ≡ R.onceOnly []
wrongRim = refl

-- Ring recognition cannot inspect an entire observation function. Put
-- an extra observation outside the support of the old and new states.
-- The guard still succeeds; the canonical relation premise does not.
outside = M.point 37 41
change : W.Rel → W.Rel
change e x y with M.same x outside | M.same y outside
... | true | true = I.yes
... | _ | _ = e x y
changed : W.State
changed = W.state (W.State.mark s) (W.State.sites s) (change (W.State.obs s)) where
  s = run (liftSites E) Top.stripEast
guardOnly : dressedRing E changed ≡ true
guardOnly = refl
notCanonical : canonical E changed → I.missing ≡ I.yes
notCanonical eq = at eq where
  at : ∀ {r t : W.Rel} → r ≡ t → r outside outside ≡ t outside outside
  at refl = refl
