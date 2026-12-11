{-# OPTIONS --safe --cubical #-}
module PGASandwichClosure where

open import Agda.Builtin.List
open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.Nat using (Nat; zero; suc)
import PGAMarkedReflection as M
import PGAInheritedRelation as I
import PGARootProjection as R
import ReflectedPGACarrier as C

-- Finite closure certificate, not a word search in a move. A state is the
-- image of the entire ordered seed under a common reflection product.
-- Test equality projectively, not by comparing word syntax or raw triples.
Frame = List M.Point
seed = I.seedSites
hinges = I.S.Top.hinges
step : M.Line → Frame → Frame
step l = M.map (M.mirror l)
L₀ = M.join M.q M.r
L₁ = M.join M.r M.s
L₂ = M.join M.s M.a
L₃ = M.join M.a M.p
f₁₂ = step L₂ (step L₁ seed)
f₁₂₁ = step L₁ f₁₂
frames = seed ∷ (M.map (λ l → step l seed) hinges M.++
         (f₁₂ ∷ f₁₂₁ ∷ M.map (λ l → step l f₁₂₁) (L₀ ∷ L₂ ∷ L₃ ∷ [])))

same : Frame → Frame → Bool
same [] [] = true
same (x ∷ xs) (y ∷ ys) = C.and (M.same x y) (same xs ys)
same _ _ = false
seen : Frame → List Frame → Bool
seen f [] = false
seen f (g ∷ gs) = C.or (same f g) (seen f gs)
admitted : Frame → Bool
admitted (p ∷ q ∷ _) = C.and (I.S.Top.live p) (I.S.Top.live q)
admitted _ = false
closedAt : Frame → M.Line → Bool
closedAt f l with admitted (step l f)
... | false = true
... | true = seen (step l f) frames
closed : M.all (λ f → M.all (closedAt f) hinges) frames ≡ true
closed = refl

-- Test every live pair in each image against the relation BEFORE the root
-- projection and hinge obstruction. No mismatch and no new seed-copy fact.
lock : ∀ {A B : Set} → (A → B → Bool) → List A → List B → Bool
lock f [] [] = true
lock f (a ∷ as) (b ∷ bs) = C.and (f a b) (lock f as bs)
lock f _ _ = false
checked : Frame → Bool
checked frame = lock (λ a x → lock (test a x) seed frame) seed frame where
  test : M.Point → M.Point → M.Point → M.Point → Bool
  test a x b y with C.and (I.S.Top.live x) (I.S.Top.live y)
  ... | false = true
  ... | true = I.sameE (I.S.source a b) (I.S.Top.relation x y)
noGain : M.all checked frames ≡ true
noGain = refl

-- Extending the sandwich to arbitrary colored peak pairs is unsound even
-- with the prefix mark gate: reflection in QR takes a blue pair to a red one.
u = M.point 2 3
v = M.point 3 2
mark-ok : admitted (step L₀ seed) ≡ true
mark-ok = refl
before : R.Peak.relation u v ≡ I.no
before = refl
after : R.Peak.relation (M.mirror L₀ u) (M.mirror L₀ v) ≡ I.yes
after = refl
