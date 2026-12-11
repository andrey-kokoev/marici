{-# OPTIONS --safe --cubical #-}
module PGASegmentImageBarrier where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Equality
import PGAMarkedReflection as M
import PGAInheritedRelation as I

-- Test a proposed uniform growth law: take the union of whole isometric
-- copies of the input. A segment image contributes BOTH endpoints, in
-- either orientation. Even axes not obtained from the input are allowed.
data Void : Set where
infix 4 _∈_
data _∈_ {X : Set} (z : X) : List X → Set where
  here : ∀ {zs} → z ∈ (z ∷ zs)
  later : ∀ {w zs} → z ∈ zs → z ∈ (w ∷ zs)

module Barrier {X : Set} (span : X → X → Bool) (out : List X) where
  -- Necessary local condition; no order, multiplicity, or choice of axes.
  data End (z l r : X) : Set where
    at-left : z ≡ l → End z l r
    at-right : z ≡ r → End z l r
  record ImageAt (z : X) : Set where
    constructor endpoints
    field left right : X
          left-live : left ∈ out
          right-live : right ∈ out
          whole : span left right ≡ true
          hit : End z left right
  Covered = ∀ z → z ∈ out → ImageAt z
  no-true : false ≡ true → Void
  no-true ()
  trans : ∀ {A : Set} {a b c : A} → a ≡ b → b ≡ c → a ≡ c
  trans refl p = p
  sym : ∀ {A : Set} {a b : A} → a ≡ b → b ≡ a
  sym refl = refl
  isolated : ∀ z → z ∈ out → (∀ x → x ∈ out → span z x ≡ false) →
             (∀ x → x ∈ out → span x z ≡ false) → Covered → Void
  isolated z live noL noR cover with cover z live
  ... | endpoints l r ll rr valid hit with hit
  ...   | at-left refl = no-true (trans (sym (noL r rr)) valid)
  ...   | at-right refl = no-true (trans (sym (noR l ll)) valid)

-- On the actual birth pentagon the shoulder r has no partner at marked
-- distance. Prove this over all members, not over a proposed set of axes.
span = I.sameLength M.p M.q
poly = M.p ∷ M.q ∷ M.rest
module B = Barrier span poly
record Unit : Set where constructor nil
record Both (A B : Set) : Set where
  constructor cons
  field head : A
        tail : B
All : ∀ {X : Set} → (X → Set) → List X → Set
All _ [] = Unit
All P (x ∷ xs) = Both (P x) (All P xs)
lookup : ∀ {X P} {x : X} {xs} → All P xs → x ∈ xs → P x
lookup ps here = Both.head ps
lookup {P = P} ps (later i) = lookup {P = P} (Both.tail ps) i
row : ∀ x → x ∈ poly → span M.r x ≡ false
row x = lookup {P = λ z → span M.r z ≡ false} (cons refl (cons refl (cons refl (cons refl (cons refl nil)))))
col : ∀ x → x ∈ poly → span x M.r ≡ false
col x = lookup {P = λ z → span z M.r ≡ false} (cons refl (cons refl (cons refl (cons refl (cons refl nil)))))
not-segment-images : B.Covered → Void
not-segment-images = B.isolated M.r (later (later here)) row col
