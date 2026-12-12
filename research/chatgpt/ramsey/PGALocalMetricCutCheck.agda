{-# OPTIONS --safe --cubical #-}
module PGALocalMetricCutCheck where

import Agda.Builtin.List
open import Agda.Builtin.Bool
open import Agda.Builtin.Maybe
open import Agda.Builtin.Equality
open import PGALocalPathExecution using (Axis; E; N)
import PGALocalMetricCut as C
import PGALocalReflectedBoundaryCheck as T
import PGAMarkedReflection as M
module W = C.W

readSites : Maybe W.State → Maybe (Agda.Builtin.List.List M.Point)
readSites nothing = nothing
readSites (just s) = just (C.sites s)
raw : ∀ a b → readSites (T.peak a b) ≡ T.oldSites (T.operand a b)
raw true E = refl
raw true N = refl
raw false E = refl
raw false N = refl

undo : Maybe W.State → Maybe W.State
undo nothing = nothing
undo (just s) = just (C.Decode.pull s)
module Case (a : Bool) (b : Axis) where
  open T.Case a b using (s; ring)
  m = W.State.mark s
  xs = W.State.sites s
  e = W.State.obs s
  old = C.O.erase xs e
  child = W.state m (xs T.B.D.++ T.B.L.fresh M.p ring) (T.B.L.relation M.p xs ring old)
  checked : C.sites child ≡ xs → just (C.Decode.pull child) ≡ just (T.restrict s)
  checked eq = T.liftJust (C.Decode.exact m xs old child refl eq (T.blank xs e) (T.B.kept M.p xs ring old))
exact : ∀ a b → undo (T.step a (T.clean a b)) ≡ T.clean a b
exact true E = Case.checked true E refl
exact true N = Case.checked true N refl
exact false E = Case.checked false E refl
exact false N = Case.checked false N refl
