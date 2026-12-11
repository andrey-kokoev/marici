{-# OPTIONS --safe --cubical #-}
module PGALocalOrderLaw where

open import Agda.Builtin.Bool
open import Agda.Builtin.Nat using (Nat; zero; suc; _==_; _<_; _-_)
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import Agda.Builtin.Equality
import PGAPartnerClosure as K
import PGASaturationLaw as L
import PGASupportJourney as J
import PGAInheritedRelation as I
import ReflectedPGACarrier as C

-- A witness consists only of current sites and known edges. No step tries
-- a completed relation. The empty witness exists even on an empty carrier.
clique : Nat → (Nat → Nat → Bool) → List Nat → Bool
clique zero f vs = true
clique (suc n) f vs = scan vs where
  scan : List Nat → Bool
  scan [] = false
  scan (z ∷ zs) = C.or (clique n f (K.sel (f z) zs)) (scan zs)

module Pass (k : Nat) (vs : List Nat) (t : K.Table) where
  module S = K.Pass vs t
  -- k is the forbidden uniform order, not a site count. This module
  -- applies to k >= 2; order 0 or 1 makes no distinct-pair deduction.
  obstruction : Bool → Nat → Nat → Bool
  obstruction c x y = witness k where
    witness : Nat → Bool
    witness (suc (suc n)) = clique n (S.has c) (K.sel (λ z → C.and (S.has c x z) (S.has c y z)) vs)
    witness _ = false
  flags = S.boundsFor (L.quotas k (J.length vs))
  module Cached (pp pn np nn : K.Table) where
    force : Bool → Nat → Nat → Bool
    force c x y = C.or (obstruction (K.not c) x y) (C.or (rule true true pp c x y) (C.or (rule true false pn c x y) (C.or (rule false true np c x y) (rule false false nn c x y)))) where open S.Pattern
    next : Nat → Nat → I.Evidence
    next x y with K.at t x y
    ... | I.ev false false with x == y
    ...   | true = I.missing
    ...   | false = I.ev (force true x y) (force false x y)
    next x y | e = e
  pass = S.table (Cached.next (S.table (flags true true)) (S.table (flags true false)) (S.table (flags false true)) (S.table (flags false false)))

  -- If y belongs to the h common neighbors of a c-edge, at least h-1
  -- other sites z must fit beside y. Each z needs at least h-2 further
  -- sites w. Reject any short witness containing a known forbidden clique
  -- in this neighborhood. These are necessary counts, not a subset fit.
  impossible : Nat → Bool → Nat → Nat → Nat → Bool
  impossible root c x y h = C.or (h == 0) (J.length viable < (h - 1)) where
    test = clique (k - 2) (S.has c)
    pool = K.sel (λ z → C.and (K.not (z == y)) (C.and (S.may c root z) (S.may c x z))) vs
    fits : Nat → Bool
    fits z = C.and (K.not (test (y ∷ z ∷ []))) (K.not (J.length (K.sel ok pool) < (h - 2))) where
      ok : Nat → Bool
      ok w = C.and (K.not (w == z)) (K.not (test (y ∷ z ∷ w ∷ [])))
    viable = K.sel fits pool
  excluded : Nat → Bool → Nat → Nat → Bool
  excluded root c x y with C.and (S.has c root x) (S.has c root y) | L.quotas k (J.length vs)
  ... | true | just q = impossible root c x y (L.Quotas.common q)
  ... | _ | _ = false
  partner : Nat → Nat → Nat → I.Evidence
  partner root x y with K.at t x y
  ... | I.ev false false with x == y
  ...   | true = I.missing
  ...   | false = I.ev (either false) (either true) where
    either : Bool → Bool
    either c = C.or (excluded root c x y) (excluded root c y x)
  partner root x y | e = e
