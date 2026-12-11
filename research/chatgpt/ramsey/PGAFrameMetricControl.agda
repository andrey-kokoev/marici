{-# OPTIONS --safe --cubical #-}
module PGAFrameMetricControl where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.Maybe
open import PGAAbstractJourney
open import PGAFrameAscentCheck using (chart)
import PGAFrameReturnLaw as L
import PGAFrameAscentLaw as A
import PGAMarkedReflection as M
import PGAInheritedRelation as I
import ReflectedPGACarrier as C

-- Negative control for the abstract interface, NOT a metric PGA model.
-- Change just one ordered congruence query on projective points: PQ = PR.
wrong : M.Point → M.Point → M.Point → M.Point → Bool
wrong a b c d = C.or (C.and (C.and (M.same a M.p) (M.same b M.q))
                             (C.and (M.same c M.p) (M.same d M.r)))
                     (I.sameLength a b c d)
control : Plane
control = record chart { congruent = wrong }
module F = Walk.Frame control M.p M.q true
module W = Walk control
module T = L.Theorem control M.p M.q true
laws : T.Local
laws = record { self = refl ; distinct = refl ; ms = refl ; ss = refl
              ; mp = refl ; sp = refl ; rp = refl ; pp = refl
              ; mx = refl ; sx = refl ; rx = refl ; px = refl }
module J = A.Theorem.Journey control M.p M.q true laws
begin = just W.start
peak = F.four F.up begin
returns : F.tour (F.tour begin) ≡ begin
returns = J.double

pairPR : Maybe W.State → I.Evidence
pairPR nothing = I.missing
pairPR (just s) = W.State.obs s M.p M.r

onPeak : Maybe W.State → Bool
onPeak nothing = false
onPeak (just s) = C.and (W.G.has (W.State.sites s) M.p) (W.G.has (W.State.sites s) M.r)
vertices : onPeak peak ≡ true
vertices = refl
separate : M.same M.p M.r ≡ false
separate = refl
correct-test : I.sameLength M.p M.q M.p M.r ≡ false
correct-test = refl
changed-test : wrong M.p M.q M.p M.r ≡ true
changed-test = refl
-- Query the actual output of the ascent, not a separately built relation.
conflict : pairPR peak ≡ I.ev true true
conflict = refl
