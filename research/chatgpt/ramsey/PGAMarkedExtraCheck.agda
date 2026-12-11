{-# OPTIONS --safe --cubical #-}
module PGAMarkedExtraCheck where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.Nat using (Nat)
import PGAReflectedMetricCheck as B
import PGAFrameAscentCheck as A
import PGARootProjection as R
import PGAInheritedRelation as I
import PGAMarkedReflection as M
import ReflectedPGACarrier as C

xs = A.Test.xs
module Root = R.Chart M.p M.q A.Test.rest (B.source B.pent)
module Hinge = Root.K

-- Check each added contribution separately. Check both orders even though
-- the counts below use one order only. Do not inspect the final closure.
check : M.Point → M.Point → Bool
check u v with M.same u v | I.sameLength M.p M.q u v
... | false | true = C.and (I.sameE (Hinge.relation u v) I.yes) (I.sameE (Root.relation u v) I.yes)
... | _ | _ = true
agree : M.all (λ u → M.all (check u) xs) xs ≡ true
agree = refl

number : (M.Point → M.Point → Bool) → Nat
number f = I.Audit.tally val xs where
  val : M.Point → M.Point → Nat
  val u v with M.same u v | I.sameLength M.p M.q u v | f u v
  ... | false | true | true = 1
  ... | _ | _ | _ = 0
hits = number (λ _ _ → true)
hingeCopies = number (λ u v → I.sameE (Hinge.extra u v) I.yes)
rootCopies = number (λ u v → I.sameE (Root.extra u v) I.yes)
hits-count : hits ≡ 12
hits-count = refl
hinge-count : hingeCopies ≡ 0
hinge-count = refl
root-count : rootCopies ≡ 1
root-count = refl

open import Agda.Builtin.Int using (negsuc; pos)
left = M.pt (negsuc 1) (pos 0) (pos 1)
rootPair : M.Point → M.Point → Bool
rootPair u v = C.or (C.and (M.same u M.p) (M.same v left)) (C.and (M.same v M.p) (M.same u left))

-- Deliberately do not assume ANY behavior of the root direction/strip tests.
-- The five-site source and generated sites are unchanged in this experiment.
module AnyRoot (par : M.Point → M.Point → M.Point → M.Point → Bool)
               (strip : M.Point → M.Point → M.Point → Bool) where
  module U = R.Root M.same M.join M.mirror I.sameLength par strip M.p M.q A.Test.rest (B.source B.pent)
  expected : Bool → I.Evidence
  expected true = I.yes
  expected false = I.missing
  detail : M.Point → M.Point → Bool
  detail u v with M.same u v | I.sameLength M.p M.q u v
  ... | false | true = C.and (I.sameE (Hinge.extra u v) I.missing) (I.sameE (U.extra u v) (expected (rootPair u v)))
  ... | _ | _ = true
  all-details : M.all (λ u → M.all (detail u) xs) xs ≡ true
  all-details = refl
