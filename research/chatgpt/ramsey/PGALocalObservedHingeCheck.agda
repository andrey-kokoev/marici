{-# OPTIONS --safe --cubical #-}
module PGALocalObservedHingeCheck where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import Agda.Builtin.Equality
open import Agda.Builtin.Nat using (Nat)
open import PGALocalPathExecution using (Axis; E; N)
import PGALocalObservedHinge as Hinge
import PGALocalSignedMirrorCheck as T
import PGAFrameAscentCheck as Ref
import PGAMarkedReflection as M
import PGAInheritedRelation as I
import PGAObservedGrid as Audit
module H = Hinge.Law Ref.chart
module W = H.W
open T using (parent; five; check; blankParent)

-- Both parent colors stem from actual reached strip states via the
-- offset-row law (T.actualE, T.actualN), not arbitrary test graphs.
east : ∀ b → check Audit.four Audit.three (H.push true (parent b)) ≡ true
east E = refl
east N = refl
north : ∀ b → check Audit.three Audit.four (H.push false (parent b)) ≡ true
north E = refl
north N = refl

module Restore (h : M.Point) where
  module S = H.C.Along M.p h
  kept : ∀ c xs e → H.C.O.Keeps xs e (S.paint c xs e)
  kept c xs e u v with W.G.has xs u
  ... | false = λ ()
  ... | true with W.G.has xs v
  ...   | false = λ ()
  ...   | true = λ _ → refl
  restored : ∀ a b → H.C.O.erase five (S.paint a five (W.State.obs (parent b))) ≡ W.State.obs (parent b)
  restored a b = H.C.O.restore five _ _ (blankParent b) (kept a five _)
run : (W.State → Maybe W.State) → Maybe W.State → Maybe W.State
run f nothing = nothing
run f (just s) = f s
back : Bool → W.State → Maybe W.State
back a s = run (H.pull a) (H.push a s)
A B : M.Point
A = T.R.offset false M.p
B = T.R.offset false (P.midpoint Ref.chart M.p M.q) where
  open import PGAAbstractJourney renaming (Plane to P)
cutE : ∀ b → back true (parent b) ≡ just (parent b)
cutE E rewrite Restore.restored B I.yes E = refl
cutE N rewrite Restore.restored A I.yes N = refl
cutN : ∀ b → back false (parent b) ≡ just (parent b)
cutN E rewrite Restore.restored A I.no E = refl
cutN N rewrite Restore.restored B I.no N = refl
