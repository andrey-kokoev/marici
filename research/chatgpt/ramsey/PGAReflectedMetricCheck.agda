{-# OPTIONS --safe --cubical #-}
module PGAReflectedMetricCheck where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.Maybe
open import PGAFrameAscentCheck using (chart; module Test; module F; begin)
import PGAAbstractJourney as A
import PGAInheritedRelation as I
import PGAMarkedReflection as M

module W = A.Walk chart
pent = F.bind F.up (F.bind F.up (F.bind F.up begin))
source : Maybe W.State → W.Rel
source nothing = W.blank
source (just s) = W.State.obs s
module Base = W.G.From M.p M.q Test.rest (source pent)

check : M.Point → M.Point → Bool
check x y with M.same x y | I.sameLength M.p M.q x y
... | false | true = I.sameE (Base.relation x y) I.yes
... | _ | _ = true
all-marked : M.all (λ x → M.all (check x) Test.xs) Test.xs ≡ true
all-marked = refl
