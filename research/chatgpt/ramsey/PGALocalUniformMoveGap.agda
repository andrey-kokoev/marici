{-# OPTIONS --safe --cubical #-}
module PGALocalUniformMoveGap where

-- Conformance probe, not a new growth primitive. Check what the existing
-- selector actually does at the marked pair. No audit is used here.
open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import PGAMonotoneGridJourney using (Path)
open import PGALocalPathExecution using (Axis; E; N)
open import PGALocalGridFirstPair
import PGALocalGridTriplePaths as T
import PGALocalFirstPair as Pair
import PGAMarkedReflection as M
import PGAFrameAscentCheck as Ref
import PGAInheritedRelation as I
open import PGAAbstractJourney using (Plane)
module W = F.G.W
open Grid

selectedE : (p : Path 1 2) → R.budget 2 forward E (up p W.start) ≡ (cap ∷ rim ∷ [])
selectedE p rewrite T.pairN p = refl
selectedN : (p : Path 2 1) → R.budget 2 forward N (up p W.start) ≡ (cap ∷ rim ∷ [])
selectedN p rewrite T.pairE p = refl

-- Reflecting each retained endpoint about its live marked edge gives
-- no new site. Equality here is the chart's projective comparison.
edge = M.join M.p M.q
fixedP : M.same (M.mirror edge M.p) M.p ≡ true
fixedP = refl
fixedQ : M.same (M.mirror edge M.q) M.q ≡ true
fixedQ = refl

-- The first fresh vertex and its observed color in the old construction
-- come from *two* specified conventions, not from that reflection.
z = Plane.midpoint Ref.chart M.q (Plane.turn Ref.chart false M.q M.p)
newSite : W.G.has pair z ≡ false
newSite = refl

-- Freshness does not decide even this first write. Use the same mark
-- and the same turn for both candidates; only one takes the midpoint.
turned = Plane.turn Ref.chart false M.q M.p
turnedFresh : W.G.has pair turned ≡ false
turnedFresh = refl
distinctChoices : M.same turned z ≡ false
distinctChoices = refl
unobservedChoices : (a : Axis) → let e = W.State.obs (run (ink a) s₂) in
  (e M.q turned ∷ e M.q z ∷ []) ≡ (I.missing ∷ I.missing ∷ [])
unobservedChoices E = refl
unobservedChoices N = refl

before : (a : Axis) → W.State.obs (run cap (run (ink a) s₂)) M.q z ≡ I.missing
before E = refl
before N = refl
after : (a : Axis) → W.State.obs (run rim (run cap (run (ink a) s₂))) M.q z ≡ Pair.forced a
after E = refl
after N = refl
