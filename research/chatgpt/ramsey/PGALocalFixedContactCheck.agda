{-# OPTIONS --safe --cubical #-}
module PGALocalFixedContactCheck where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Equality
open import Agda.Builtin.Maybe
open import PGAAbstractJourney using (Plane)
import PGALocalFixedContactLimit as Bound
import PGALocalSignedMirrorCheck as Test
import PGAFrameAscentCheck as Ref
import PGAMarkedReflection as M
import PGAInheritedRelation as I
import PGAObservedGrid as Audit
open import PGALocalPathExecution using (E; N)
open import ReflectedPGACarrier using (or; and)
module B = Bound.Limit Ref.chart
module A = Audit.Test Ref.chart
module W = A.W
open Test using (module R; module S; module C; five; parent)

-- The two old neighbors of the fixed origin and their two images, in
-- the actual stored order. There is no assumption on their six edges.
b = R.offset false (Plane.midpoint Ref.chart M.p M.q)
c = R.offset false M.q
b′ = S.mir b
c′ = S.mir c
eight = C._++_ five (S.copies five five)
sub : B.K.Sub (M.p ∷ b ∷ c ∷ b′ ∷ c′ ∷ []) eight
sub = take (pass (take (take (pass (pass (take (take nil))))))) where open B.K

-- Test all four star contacts on each actual child. Other pairs are
-- NOT read in this test. The following theorem allows arbitrary rewrites
-- of those other pairs, not just the six signed-cover choices.
spokes : I.Evidence → Maybe W.State → Bool
spokes k nothing = false
spokes k (just t) = A.all (λ x → I.sameE (W.State.obs t M.p x) k) (b ∷ c ∷ b′ ∷ c′ ∷ [])
spokesE : spokes I.no (C.push true (parent E)) ≡ true
spokesE = refl
spokesN : spokes I.yes (C.push false (parent N)) ≡ true
spokesN = refl

andFalse : ∀ u → and u false ≡ false
andFalse false = refl
andFalse true = refl
orTrue : ∀ u → or u true ≡ true
orTrue false = refl
orTrue true = refl

module Recolor (smallIsYes : Bool) (f : M.Point → M.Point → Bool) where
  ink : Bool → Bool → I.Evidence
  ink true true = I.yes
  ink true false = I.no
  ink false true = I.no
  ink false false = I.yes
  e : W.Rel
  e x y = ink smallIsYes (f x y)
  t = W.state (W.arc M.p M.q) eight e
  module H = B.Star (ink smallIsYes true) (ink smallIsYes false) e M.p b c b′ c′
  sameBit : ∀ h v → I.sameE (ink h v) (ink h v) ≡ true
  sameBit true true = refl
  sameBit true false = refl
  sameBit false true = refl
  sameBit false false = refl
  agrees : ∀ x y v → f x y ≡ v → H.On (ink smallIsYes v) x y
  agrees x y v eq rewrite eq = sameBit smallIsYes v
  binary : ∀ x y → H.Binary x y
  binary x y with f x y in eq
  ... | true = H.s (agrees x y true eq)
  ... | false = H.l (agrees x y false eq)
  on : ∀ x → f M.p x ≡ true → H.On (ink smallIsYes true) M.p x
  on x hx rewrite hx = sameBit smallIsYes true
  fails : f M.p b ≡ true → f M.p c ≡ true → f M.p b′ ≡ true → f M.p c′ ≡ true → H.Fail eight
  fails h i j k = H.limit sub (on _ h) (on _ i) (on _ j) (on _ k)
    (binary b c) (binary b b′) (binary b c′) (binary c b′) (binary c c′) (binary b′ c′)

rejectE : ∀ f → let module T = Recolor false f in
  T.H.Fail eight → A.check Audit.four Audit.three T.t ≡ false
rejectE f (B.Star.three eq) rewrite eq | orTrue (A.clique 4 I.yes (Recolor.e false f) eight) = andFalse _
rejectE f (B.Star.four eq) rewrite eq = andFalse _
rejectN : ∀ f → let module T = Recolor true f in
  T.H.Fail eight → A.check Audit.three Audit.four T.t ≡ false
rejectN f (B.Star.three eq) rewrite eq = andFalse _
rejectN f (B.Star.four eq) rewrite eq | orTrue (A.clique 3 I.yes (Recolor.e true f) eight) = andFalse _
