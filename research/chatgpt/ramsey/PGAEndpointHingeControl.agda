{-# OPTIONS --safe --cubical #-}
module PGAEndpointHingeControl where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
import PGAMarkedReflection as M
import PGABoundaryReadback as B
import PGAInheritedRelation as I
import PGARootProjection as R
import PGAAbstractJourney as A
import PGAClosedJourney as D
import PGAPartnerClosure as K
import PGALocalOrderLaw as Law
import PGASupportJourney as J

-- The marked boundary is ordered p,q,r,s,a. The two other sides incident
-- to a marked endpoint are q-r and a-p, in boundary order.
hs = M.join M.q M.r ∷ M.join M.a M.p ∷ []
module Source = R.RootHinges M.same M.join M.mirror I.sameLength B.parallel R.strip M.p M.q M.rest I.S.source hs
plane : A.Plane
plane = record { Point = M.Point ; Line = M.Line ; same = M.same ; join = M.join
  ; mirror = M.mirror ; congruent = I.sameLength ; parallel = B.parallel ; perp = B.perp
  ; closer = B.closer ; strip = R.strip ; turn = λ h p q → J.local h p q 0 2
  ; midpoint = λ p q → J.local true p q 1 0 }
module W = A.Walk plane
xs = W.unique (W.images I.seedSites hs)
size : W.length xs ≡ 11
size = refl
raw = D.encode xs Source.relation
vs = K.range (W.length xs)
seeded = K.Pass.table vs raw (Law.Pass.partner 4 vs raw (W.index M.p xs))
module Audit = D.Audit xs raw
before : Audit.count ≡ 33
before = refl
no-seed : seeded ≡ raw
no-seed = refl
closed = D.encode xs (W.fill 4 M.p xs Source.relation)
module Final = D.Audit xs closed
after : Final.count ≡ 33
after = refl

