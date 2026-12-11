{-# OPTIONS --safe --cubical #-}
module PGAOrderClosureCheck where

open import Agda.Builtin.Equality
open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Nat using (Nat; suc)
import PGALocalOrderLaw as L
import PGAClosedJourney as D
import PGAPartnerClosure as K
import PGAClosureStages as S
import PGAClosureCertificate as C
import PGAInheritedRelation as I
import PGASupportJourney as J
import PGAMarkedReflection as M

-- Use the same update at both orders. Delete an actual pentagon edge in
-- both directions. It must be recovered, not copied from the input.
pentSites = I.seedSites
pent = D.encode pentSites I.S.source
vs₃ = K.range (J.length pentSites)
a = D.index M.p pentSites
b = D.index M.q pentSites
open import Agda.Builtin.Nat using (_==_)
mask : Nat → Nat → I.Evidence
mask x y with x == a | y == b | x == b | y == a
... | true | true | _ | _ = I.missing
... | _ | _ | true | true = I.missing
... | _ | _ | _ | _ = K.at pent x y
broken = K.Pass.table vs₃ pent mask
repaired : L.Pass.pass 3 vs₃ broken ≡ pent
repaired = refl

-- Check on the 61 live peak observations, using the geometric root. The
-- earlier certificate's tables occur only in this proof, never in an update.
vs = S.vs
seed = K.Pass.table vs S.t₀ (L.Pass.partner 4 vs S.t₀ S.p)
first : seed ≡ S.t₁
first = refl
step = L.Pass.pass 4 vs
module It = D.Iterate step (D.zipEq (D.zipEq I.sameE))
link : ∀ n a b → step a ≡ b → D.zipEq (D.zipEq I.sameE) b a ≡ false →
       It.go n b ≡ S.t₁₀ → It.go (suc n) a ≡ S.t₁₀
link n a b eq diff = C.trans {a = It.go (suc n) a} {b = It.go n b} {c = S.t₁₀} (It.advance n a b eq diff)
rounds : It.go 136 S.t₁ ≡ S.t₁₀
rounds = link 135 S.t₁ S.t₂ refl refl (link 134 S.t₂ S.t₃ refl refl
  (link 133 S.t₃ S.t₄ refl refl (link 132 S.t₄ S.t₅ refl refl
  (link 131 S.t₅ S.t₆ refl refl (link 130 S.t₆ S.t₇ refl refl
  (link 129 S.t₇ S.t₈ refl refl (link 128 S.t₈ S.t₉ refl refl
  (link 127 S.t₉ S.t₁₀ refl refl (It.stop 126 S.t₁₀ refl refl)))))))))
