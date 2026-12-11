{-# OPTIONS --safe --cubical #-}
module PGAPartnerClosure where

open import Agda.Builtin.Bool
open import Agda.Builtin.Nat using (Nat; zero; suc; _==_)
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import Agda.Builtin.Equality
import ReflectedPGACarrier as C
import PGAInheritedRelation as I
import PGASaturationLaw as Law
import PGASupportJourney as J
import PGAPartialJourney as P
import PGAMarkedReflection as M
open I using (Evidence; missing; yes; no; merge)

-- Local indices address live sites. Their numerical values enter no rule.
Table = List (List Evidence)
get : ∀ {A : Set} → A → Nat → List A → A
get d _ [] = d
get d zero (x ∷ _) = x
get d (suc n) (_ ∷ xs) = get d n xs
at : Table → Nat → Nat → Evidence
at t x y = get missing y (get [] x t)
range : Nat → List Nat
range zero = []
range (suc n) = zero ∷ M.map suc (range n)
not : Bool → Bool
not true = false
not false = true
sign : Bool → Evidence
sign true = yes
sign false = no
sel : ∀ {A : Set} → (A → Bool) → List A → List A
sel f [] = []
sel f (x ∷ xs) with f x
... | true = x ∷ sel f xs
... | false = sel f xs
any : ∀ {A : Set} → (A → Bool) → List A → Bool
any f xs = not (M.all (λ x → not (f x)) xs)
link : (Nat → Nat → Bool) → List Nat → Bool
link f [] = false
link f (z ∷ zs) = C.or (any (f z) zs) (link f zs)

module Pass (vs : List Nat) (t : Table) where
  has : Bool → Nat → Nat → Bool
  has c i j = I.sameE (at t i j) (sign c)
  may : Bool → Nat → Nat → Bool
  may c i j = C.and (not (i == j)) (not (has (not c) i j))
  table : (Nat → Nat → Evidence) → Table
  table f = M.map (λ i → M.map (f i) vs) vs

  -- Would x,y close a uniform four? Need one actual edge between two
  -- common witnesses, not merely two separate candidates.
  four : Bool → Nat → Nat → Bool
  four c x y = link (has c) (sel (λ z → C.and (has c x z) (has c y z)) vs)

  -- If root--x and root--y are c, and x--y were c, then y is one of
  -- three common c-neighbors of root,x. Two compatible partners must
  -- remain, and the edge between those partners must permit the other sign.
  excluded : Nat → Bool → Nat → Nat → Bool
  excluded root c x y with C.and (has c root x) (has c root y)
  ... | false = false
  ... | true = not (link (may (not c)) partners) where
    partners = sel (λ z → C.and (may c root z) (C.and (may c x z) (may (not c) y z))) vs
  partner : Nat → Nat → Nat → Evidence
  partner root x y with at t x y
  ... | I.ev false false with x == y
  ...   | true = missing
  ...   | false = I.ev (either false) (either true) where
    either : Bool → Bool
    either c = C.or (excluded root c x y) (excluded root c y x)
  partner root x y | e = e

  -- For each pattern at a known anchor pair cache two flags:
  -- exact candidate count, exact confirmed count. Distinct sites only.
  counts : Bool → Bool → Nat → Nat → Nat → Evidence
  counts i j a b n = I.ev (possible == n) (certain == n) where
    possible = J.length (sel (λ z → C.and (may i a z) (may j b z)) vs)
    certain = J.length (sel (λ z → C.and (has i a z) (has j b z)) vs)
  quota : Law.Quotas → Bool → Bool → Nat
  quota q true true = Law.Quotas.common q
  quota q false false = Law.Quotas.opposite q
  quota q _ _ = Law.Quotas.mixed q
  boundsFor : Maybe Law.Quotas → Bool → Bool → Nat → Nat → Evidence
  boundsFor nothing _ _ _ _ = missing
  boundsFor (just q) i j a b with at t a b
  ... | I.ev true false = counts i j a b (quota q i j)
  ... | I.ev false true = counts i j a b (quota q (not i) (not j))
  ... | _ = missing
  -- Existing four-obstruction pass. Its capacities now come from the
  -- same arithmetic law as the triangle case, not from stored counts.
  bounds = boundsFor (Law.quotas 4 (J.length vs))

  module Pattern (i j : Bool) (flags : Table) where
    via : Bool → Nat → Nat → Nat → Bool
    via wanted x y a with may i a y | at flags a x
    ... | true | I.ev exact full with I.sameE (sign wanted) (sign j)
    ...   | true = exact
    ...   | false = C.and full (has i a y)
    via wanted x y a | _ | _ = false
    rule : Bool → Nat → Nat → Bool
    rule c x y = any (λ a → C.or (via c x y a) (via c y x a)) vs
  module Cached (pp pn np nn : Table) where
    force : Bool → Nat → Nat → Bool
    force c x y = C.or (four (not c) x y) (C.or (rule true true pp c x y) (C.or (rule true false pn c x y) (C.or (rule false true np c x y) (rule false false nn c x y)))) where open Pattern
    next : Nat → Nat → Evidence
    next x y with at t x y
    ... | I.ev false false with x == y
    ...   | true = missing
    ...   | false = I.ev (force true x y) (force false x y)
    next x y | e = e
  pass = table (Cached.next (table (bounds true true)) (table (bounds true false)) (table (bounds false true)) (table (bounds false false)))
