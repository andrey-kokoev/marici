{-# OPTIONS --safe --cubical #-}
module PGAClosureStages where

import Agda.Builtin.Nat
open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import Agda.Builtin.Equality
open import Agda.Builtin.Unit
import Agda.Builtin.Reflection as B
open import PGAPartnerClosure
open import PGAClosedJourney
import PGAPartialJourney as P
import PGASupportJourney as J
import PGAMarkedReflection as M
import PGAInheritedRelation as I

-- Stage the kernel computation. These normal forms are proof checkpoints,
-- never inputs to the move. No external code or oracle in the certificate.
macro
  freeze : B.Term → B.Term → B.TC ⊤
  freeze t hole = B.bindTC (B.debugPrint "pga" 1 (B.termErr t ∷ [])) (λ _ → B.bindTC (B.normalise t) (B.unify hole))

carrier : P.Carrier
carrier = unbox P.peak where
  unbox : Maybe P.Carrier → P.Carrier
  unbox nothing = P.origin
  unbox (just c) = c
xs = J.State.sites (P.Carrier.support carrier)
r = P.Carrier.edge carrier
vs = range 17
t₀ : Table
t₀ = freeze (encode xs r)
raw : encode xs r ≡ t₀
raw = refl
p = index M.p xs
seeded = Pass.table vs t₀ (Pass.partner vs t₀ p)
t₁ : Table
t₁ = freeze seeded
s₁ : seeded ≡ t₁
s₁ = refl
step = Pass.pass vs
t₂ t₃ t₄ t₅ t₆ t₇ t₈ t₉ t₁₀ : Table
t₂ = freeze (step t₁)
t₃ = freeze (step t₂)
t₄ = freeze (step t₃)
t₅ = freeze (step t₄)
t₆ = freeze (step t₅)
t₇ = freeze (step t₆)
t₈ = freeze (step t₇)
t₉ = freeze (step t₈)
t₁₀ = freeze (step t₉)

stage-audit : Audit.count xs t₁₀ ≡ 136
stage-audit = refl
