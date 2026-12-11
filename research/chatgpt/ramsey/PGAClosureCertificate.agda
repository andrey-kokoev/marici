{-# OPTIONS --safe --cubical #-}
module PGAClosureCertificate where

import Agda.Builtin.Reflection as B
open import Agda.Builtin.List
open import Agda.Builtin.Bool
open import Agda.Builtin.Nat using (suc)
open import Agda.Builtin.Equality
open import Agda.Builtin.Maybe
open import PGAPartnerClosure
open import PGAClosedJourney
open import PGAClosureStages
import PGAInheritedRelation as I
import PGAMarkedReflection as M
import PGAPartialJourney as P
import PGASupportJourney as J

trans : ∀ {A : Set} {a b c : A} → a ≡ b → b ≡ c → a ≡ c
trans refl eq = eq
cong : ∀ {A B : Set} (f : A → B) {x y} → x ≡ y → f x ≡ f y
cong f refl = refl

open Iterate step (zipEq (zipEq I.sameE)) using (advance; stop)

-- Compose at explicit intermediate tables: do not normalize a growing
-- nest of passes during type inference.
link-step : ∀ n a b → step a ≡ b → zipEq (zipEq I.sameE) b a ≡ false →
            close n vs b ≡ t₁₀ → close (suc n) vs a ≡ t₁₀
link-step n a b eq diff = trans {a = close (suc n) vs a} {b = close n vs b} {c = t₁₀} (advance n a b eq diff)
unquoteDecl = B.debugPrint "pga" 1 (B.strErr "compose" ∷ [])
rounds : close 136 vs t₁ ≡ t₁₀
rounds = link-step 135 t₁ t₂ refl refl (link-step 134 t₂ t₃ refl refl
  (link-step 133 t₃ t₄ refl refl (link-step 132 t₄ t₅ refl refl
  (link-step 131 t₅ t₆ refl refl (link-step 130 t₆ t₇ refl refl
  (link-step 129 t₇ t₈ refl refl (link-step 128 t₈ t₉ refl refl
  (link-step 127 t₉ t₁₀ refl refl (stop 126 t₁₀ refl refl)))))))))
unquoteDecl = B.debugPrint "pga" 1 (B.strErr "rounds checked" ∷ [])
seed : Table → Table
seed t = Pass.table vs t (Pass.partner vs t p)
computed : complete xs M.p r ≡ t₁₀
computed = trans {a = close 136 vs (seed (encode xs r))} {b = close 136 vs t₁} {c = t₁₀}
  (cong (close 136 vs) {x = seed (encode xs r)} {y = t₁}
    (trans {a = seed (encode xs r)} {b = seeded} {c = t₁}
      (cong seed {x = encode xs r} {y = t₀} raw) s₁)) rounds

unquoteDecl = B.debugPrint "pga" 1 (B.strErr "computed checked" ∷ [])
support = P.Carrier.support carrier
readAudit : Table → Result
readAudit t = runAudit (just (P.carrier support (readback xs r t)))
auditTable : Table → Result
auditTable t = report A.count A.exceptions A.symmetric A.diagonal where module A = Audit xs t
delivered : encode xs (readback xs r t₁₀) ≡ t₁₀
delivered = refl
checked : auditTable t₁₀ ≡ report 136 0 true true
checked = refl
unquoteDecl = B.debugPrint "pga" 1 (B.strErr "delivered checked" ∷ [])
final-audit : readAudit t₁₀ ≡ report 136 0 true true
final-audit = trans {a = auditTable (encode xs (readback xs r t₁₀))} {b = auditTable t₁₀} {c = report 136 0 true true}
  (cong auditTable {x = encode xs (readback xs r t₁₀)} {y = t₁₀} delivered) checked
unquoteDecl = B.debugPrint "pga" 1 (B.strErr "final audit checked" ∷ [])
box : Table → Maybe P.Carrier
box t = just (P.carrier support (readback xs r t))
prior = T.S.bind T.S.up (T.S.bind T.S.up (T.S.bind T.S.up start))
lower = T.S.bind T.up (T.S.bind T.up (T.S.bind T.up start))
lower-ok : lower ≡ prior
lower-ok = refl
lifted : peak ≡ T.finish P.peak
lifted = cong (T.S.bind T.up) {x = lower} {y = prior} lower-ok
unquoteDecl = B.debugPrint "pga" 1 (B.strErr "lower checked" ∷ [])
-- Move the concrete table equality under finish before inspecting the audit.
peak-form : T.finish P.peak ≡ box (complete xs M.p r)
peak-form = refl
unquoteDecl = B.debugPrint "pga" 1 (B.strErr "peak form checked" ∷ [])
peak-table : peak ≡ box t₁₀
peak-table = trans {a = peak} {b = box (complete xs M.p r)} {c = box t₁₀}
  (trans {a = peak} {b = T.finish P.peak} {c = box (complete xs M.p r)} lifted peak-form)
  (cong box {x = complete xs M.p r} {y = t₁₀} computed)
full : runAudit peak ≡ report 136 0 true true
full = trans {a = runAudit peak} {b = runAudit (box t₁₀)} {c = report 136 0 true true}
  (cong runAudit {x = peak} {y = box t₁₀} peak-table) final-audit
