{-# OPTIONS --safe --cubical #-}
module PGAExposedMovedCheck where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
import Agda.Builtin.Reflection as TC
import PGAExposedJourney as X
import PGAAbstractFrameCheck as T
import PGABoundaryReadback as B
import PGAMarkedReflection as M
import PGAClosedJourney as D
import PGARootProjection as R
import PGAClosureCertificate as C
import PGAOrderClosureCheck as Order
import PGAClosureStages as St
import PGAPartnerClosure as K
open T.W
open State

-- (x,y) -> (y+1,x-1): vertical mark, reversed orientation.
module J = X.Journey B.p′ B.q′ false
step = J.Base.bind J.up
one = step T.begin
segment = step one
pent = step segment
top = step pent
sizes : M.map (λ s → length (sites (T.unbox s))) (T.begin ∷ one ∷ segment ∷ pent ∷ top ∷ []) ≡ 0 ∷ 1 ∷ 2 ∷ 5 ∷ 17 ∷ []
sizes = refl
stop : step top ≡ nothing
stop = refl
first-return : J.tour T.begin ≡ T.begin
first-return = refl
second-return : J.tour (J.tour T.begin) ≡ T.begin
second-return = refl
first-peak : J.ascend (J.tour T.begin) ≡ top
first-peak = refl
last-peak = J.ascend (J.tour (J.tour T.begin))
second-peak : last-peak ≡ top
second-peak = refl
restored-mark : mark (T.unbox last-peak) ≡ arc B.p′ B.q′
restored-mark = refl

-- Prove correspondence in storage order before comparing relation tables.
xs = sites (T.unbox top)
placed : D.zipEq M.same xs (M.map B.place T.xs) ≡ true
placed = refl
unquoteDecl = TC.debugPrint "pga" 1 (TC.strErr "placed" ∷ [])
module Source = R.Chart B.p′ B.q′ B.rest′ (obs (T.unbox pent))
raw = Source.relation
before : D.encode xs raw ≡ St.t₀
before = refl
unquoteDecl = TC.debugPrint "pga" 1 (TC.strErr "raw" ∷ [])
expansion = T.close (T.seed (D.encode xs raw))
closed : expansion ≡ St.t₁₀
closed = C.trans {a = expansion} {b = T.close (T.seed St.t₀)} {c = St.t₁₀}
  (C.cong (λ t → T.close (T.seed t)) {x = D.encode xs raw} {y = St.t₀} before)
  (C.trans {a = T.close (T.seed St.t₀)} {b = T.close St.t₁} {c = St.t₁₀}
    (C.cong T.close {x = T.seed St.t₀} {y = St.t₁} T.seed-eq) Order.rounds)
build : K.Table → Maybe State
build t = just (state (arc B.p′ B.q′) xs (deliver xs raw t))
form : top ≡ build expansion
form = refl
unquoteDecl = TC.debugPrint "pga" 1 (TC.strErr "form" ∷ [])
box : top ≡ build St.t₁₀
box = C.trans {a = top} {b = build expansion} {c = build St.t₁₀} form
  (C.cong build {x = expansion} {y = St.t₁₀} closed)
look : Maybe State → K.Table
look s = D.encode xs (obs (T.unbox s))
delivered : look (build St.t₁₀) ≡ St.t₁₀
delivered = refl
actual : look last-peak ≡ St.t₁₀
actual = C.trans {a = look top} {b = look (build St.t₁₀)} {c = St.t₁₀}
  (C.cong look {x = top} {y = build St.t₁₀} box) delivered
full : C.auditTable (look last-peak) ≡ D.report 136 0 true true
full = C.trans {a = C.auditTable (look last-peak)} {b = C.auditTable St.t₁₀} {c = D.report 136 0 true true}
  (C.cong C.auditTable {x = look last-peak} {y = St.t₁₀} actual) C.checked
