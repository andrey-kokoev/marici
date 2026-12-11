{-# OPTIONS --safe --cubical #-}
module PGAAbstractFrameCheck where

open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import PGAAbstractJourney
import Agda.Builtin.Reflection as TC
import PGAMarkedReflection as M
import PGABoundaryReadback as B
import PGASupportJourney as J
import PGARootProjection as R
import PGAInheritedRelation as I
import ReflectedPGACarrier as C
import PGAPartnerClosure as K
import PGAClosedJourney as D
import PGAClosureStages as St
import PGAClosureCertificate as Cert
import PGAOrderClosureCheck as Order
import PGALocalOrderLaw as Law

chart : Plane
chart = record { Point = M.Point ; Line = M.Line ; same = M.same ; join = M.join
  ; mirror = M.mirror ; congruent = I.sameLength ; parallel = B.parallel ; perp = B.perp
  ; closer = B.closer ; strip = R.strip ; turn = λ h p q → J.local h p q 0 2
  ; midpoint = λ p q → J.local true p q 1 0 }
module W = Walk chart
module F = W.Frame M.p M.q true
begin = just W.start
one = F.bind F.up begin
segment = F.bind F.up one
pent = F.bind F.up segment
top = F.bind F.up pent
unbox : Maybe W.State → W.State
unbox nothing = W.start
unbox (just s) = s
open W.State
sizes : M.map (λ s → W.length (sites (unbox s))) (begin ∷ one ∷ segment ∷ pent ∷ top ∷ []) ≡ 0 ∷ 1 ∷ 2 ∷ 5 ∷ 17 ∷ []
sizes = refl
-- The 2-site segment is an intermediate birth step, not [3,3].
-- Check the actual [3,3] relation, not a separately supplied pentagon.
pentagon : I.agrees I.seedSites (obs (unbox pent)) I.S.source ≡ true
pentagon = refl
legalTriple : M.Point → M.Point → M.Point → Bool
legalTriple x y z with M.same x y | M.same y z | M.same z x
... | false | false | false = K.not (C.and (I.sameE (e x y) (e y z)) (I.sameE (e y z) (e z x))) where e = obs (unbox pent)
... | _ | _ | _ = true
ps = sites (unbox pent)
legal33 : M.all (λ x → M.all (λ y → M.all (legalTriple x y) ps) ps) ps ≡ true
legal33 = refl
bottom : F.bind F.down begin ≡ nothing
bottom = refl
top-stop : F.bind F.up top ≡ nothing
top-stop = refl
mark44 : mark (unbox top) ≡ W.arc M.p M.q
mark44 = refl
cut : I.agrees I.seedSites (obs (unbox (F.bind F.down top))) (obs (unbox pent)) ≡ true
cut = refl
first-return : F.tour begin ≡ begin
first-return = refl
first-peak : F.four F.up (F.tour begin) ≡ top
first-peak = refl
double : F.tour (F.tour begin) ≡ begin
double = refl
restores : F.four F.up (F.tour (F.tour begin)) ≡ top
restores = refl

-- Connect the abstract ascent to the checked closure on its *computed*
-- ordered sites. Do not equate predicates at points outside the carrier.
xs = sites (unbox top)
module Raw = R.Chart M.p M.q M.rest (obs (unbox pent))
raw = Raw.relation
unquoteDecl = TC.debugPrint "pga" 1 (TC.strErr "support and cut checked" ∷ [])
before : D.encode xs raw ≡ St.t₀
before = refl
seed : K.Table → K.Table
seed t = K.Pass.table St.vs t (Law.Pass.partner 4 St.vs t (W.index M.p xs))
seed-eq : seed St.t₀ ≡ St.t₁
seed-eq = refl
unquoteDecl = TC.debugPrint "pga" 1 (TC.strErr "seed checked" ∷ [])
close = Order.It.go 136
closed : close (seed (D.encode xs raw)) ≡ St.t₁₀
closed = Cert.trans {a = close (seed (D.encode xs raw))} {b = close St.t₁} {c = St.t₁₀}
  (Cert.cong close {x = seed (D.encode xs raw)} {y = St.t₁}
    (Cert.trans {a = seed (D.encode xs raw)} {b = seed St.t₀} {c = St.t₁}
      (Cert.cong seed {x = D.encode xs raw} {y = St.t₀} before) seed-eq)) Order.rounds

-- Observe the real result, retaining any live geometric evidence.
output : K.Table → I.G.Rel
output = W.deliver xs raw
materialize : K.Table → K.Table
materialize t = D.encode xs (output t)
last : materialize St.t₁₀ ≡ St.t₁₀
last = refl
unquoteDecl = TC.debugPrint "pga" 1 (TC.strErr "materialization checked" ∷ [])
build : K.Table → Maybe W.State
build t = just (W.state (W.arc M.p M.q) xs (output t))
expansion = close (seed (D.encode xs raw))
form : top ≡ build expansion
form = refl
unquoteDecl = TC.debugPrint "pga" 1 (TC.strErr "peak form checked" ∷ [])
box-ok : top ≡ build St.t₁₀
box-ok = Cert.trans {a = top} {b = build expansion} {c = build St.t₁₀} form
  (Cert.cong build {x = expansion} {y = St.t₁₀} closed)
look : Maybe W.State → K.Table
look s = D.encode xs (obs (unbox s))
actual : look top ≡ St.t₁₀
actual = Cert.trans {a = look top} {b = look (build St.t₁₀)} {c = St.t₁₀}
  (Cert.cong look {x = top} {y = build St.t₁₀} box-ok) last
unquoteDecl = TC.debugPrint "pga" 1 (TC.strErr "actual checked" ∷ [])
full : Cert.auditTable (D.encode xs (obs (unbox top))) ≡ D.report 136 0 true true
full = Cert.trans {a = Cert.auditTable (D.encode xs (obs (unbox top)))} {b = Cert.auditTable St.t₁₀} {c = D.report 136 0 true true}
  (Cert.cong Cert.auditTable {x = D.encode xs (obs (unbox top))} {y = St.t₁₀} actual) Cert.checked
