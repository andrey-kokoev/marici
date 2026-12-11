{-# OPTIONS --safe --cubical #-}
module PGAClosedJourney where

open import PGAPartnerClosure
open import Agda.Builtin.Nat using (Nat; zero; suc)
open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import Agda.Builtin.Equality
import PGAInheritedRelation as I
import PGASupportJourney as J
import PGAPartialJourney as P
import PGAMarkedReflection as M
import PGAFourClosure as F
import ReflectedPGACarrier as C

zipEq : ∀ {A : Set} → (A → A → Bool) → List A → List A → Bool
zipEq _ [] [] = true
zipEq f (a ∷ as) (b ∷ bs) = C.and (f a b) (zipEq f as bs)
zipEq _ _ _ = false
module Iterate {A : Set} (f : A → A) (eq : A → A → Bool) where
  go : Nat → A → A
  go zero t = t
  go (suc n) t with f t
  ... | s with eq s t
  ...   | true = t
  ...   | false = go n s
  advance : ∀ n a b → f a ≡ b → eq b a ≡ false → go (suc n) a ≡ go n b
  advance n a .(f a) refl diff rewrite diff = refl
  stop : ∀ n a → f a ≡ a → eq a a ≡ true → go (suc n) a ≡ a
  stop n a same test rewrite same | test = refl
close : Nat → List Nat → Table → Table
close n vs = Iterate.go (Pass.pass vs) (zipEq (zipEq I.sameE)) n

index : M.Point → List M.Point → Nat
index _ [] = zero
index p (x ∷ xs) with M.same p x
... | true = zero
... | false = suc (index p xs)
encode : List M.Point → I.G.Rel → Table
encode xs r = M.map (λ x → M.map (r x) xs) xs
complete : List M.Point → M.Point → I.G.Rel → Table
complete xs p r = close 136 vs (S.table (S.partner (index p xs))) where
  vs = range (J.length xs)
  module S = Pass vs (encode xs r)

-- Keep prior observations. On a missing distinct pair, read the result
-- of the bounded deduction. Out-of-carrier indices default to missing.
readback : List M.Point → I.G.Rel → Table → I.G.Rel
readback xs r t x y with r x y
... | I.ev false false with M.same x y
...   | true = I.missing
...   | false = at t (index x xs) (index y xs)
readback xs r t x y | e = e
module Moves (birth : J.BirthFrame) where
  module S = P.Moves birth
  finish : Maybe P.Carrier → Maybe P.Carrier
  finish (just c@(P.carrier h@(J.state (J.arc p _) xs) r)) with J.length xs
  ... | 17 = just (P.carrier h (readback xs r (complete xs p r)))
  ... | _ = just c
  finish c = c
  up : P.Carrier → Maybe P.Carrier
  up c = finish (S.up c)
  ascend = S.four up
  tour : Maybe P.Carrier → Maybe P.Carrier
  tour c = S.four S.down (ascend c)

module T = Moves J.frame₀
start = just P.origin
peak = T.ascend start
cut : P.check I.S.source I.seedSites (T.S.bind T.S.down peak) ≡ true
cut = refl
double : T.tour (T.tour start) ≡ start
double = refl
same-peak : T.ascend (T.tour (T.tour start)) ≡ peak
same-peak = refl

-- Materialize the live peak once for the exhaustive audit. No fitted relation.
module Audit (xs : List M.Point) (t : Table) where
  vs = range (J.length xs)
  count = I.Audit.tally (λ x y → I.Audit.val {Nat} (at t x y)) vs
  exceptions = F.Audit.exceptions (at t) vs
  symmetric = M.all (λ x → M.all (λ y → I.sameE (at t x y) (at t y x)) vs) vs
  diagonal = M.all (λ x → I.sameE (at t x x) I.missing) vs

record Result : Set where
  constructor report
  field count exceptions : Nat
        symmetric diagonal : Bool
runAudit : Maybe P.Carrier → Result
runAudit (just (P.carrier (J.state _ xs) r)) = audit (encode xs r) where
  audit : Table → Result
  audit t = report A.count A.exceptions A.symmetric A.diagonal where module A = Audit xs t
runAudit nothing = report 0 0 false false
