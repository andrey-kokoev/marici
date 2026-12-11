{-# OPTIONS --safe --cubical #-}
module PGACapacityJourney where

open import Agda.Builtin.Bool
open import Agda.Builtin.Nat using (Nat; zero; suc)
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import Agda.Builtin.Equality
import PGAPartialJourney as P
import PGASupportJourney as J
import PGAMarkedReflection as M
import PGAInheritedRelation as I
import PGARootProjection as R
import ReflectedPGACarrier as C

-- Count the mixed patterns (+,-) and (-,+) at the current root and a
-- second site. Once four are known, no fifth site may have that pattern.
-- Count only on the 17 distinct output sites of the support move.
select : (M.Point → Bool) → List M.Point → List M.Point
select f [] = []
select f (x ∷ xs) with f x
... | true = x ∷ select f xs
... | false = select f xs
four : List M.Point → Bool
four (_ ∷ _ ∷ _ ∷ _ ∷ []) = true
four _ = false
module Rule (p : M.Point) (xs : List M.Point) (r : I.G.Rel) where
  classOf : M.Point → I.Evidence → M.Point → Bool
  classOf x e y = I.sameE (r x y) e
  full : I.Evidence → I.Evidence → List M.Point
  full c d = select (λ a → four (select (classOf a d) pool)) xs
    where pool = select (classOf p c) xs
  side : M.Point → M.Point → I.Evidence
  side x y with r p y
  ... | I.ev true false with M.contains (full I.yes I.no) x
  ...   | true = I.yes
  ...   | false = I.missing
  side x y | I.ev false true with M.contains (full I.no I.yes) x
  ...   | true = I.no
  ...   | false = I.missing
  side x y | _ = I.missing
  result : I.G.Rel
  result x y with r x y
  ... | I.ev false false with C.or (M.same x y) (C.or (M.same x p) (M.same y p))
  ...   | false = I.merge (side x y) (side y x)
  ...   | true = I.missing
  result x y | e = e

module Moves (birth : J.BirthFrame) where
  module S = P.Moves birth
  finish : Maybe P.Carrier → Maybe P.Carrier
  finish (just c@(P.carrier h@(J.state (J.arc p _) xs) r)) with J.length xs
  ... | 17 = just (P.carrier h (I.restrict xs (Rule.result p xs r)))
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
-- Read the new observation from the actual ascent. Check the whole
-- carrier on the next ascent by definitional equality, not a pair table.
u = M.mirror (M.join M.a M.p) M.q
observe : Maybe P.Carrier → I.Evidence
observe nothing = I.missing
observe (just c) = P.Carrier.edge c M.s u
first : observe peak ≡ I.yes
first = refl
cut : P.check I.S.source I.seedSites (T.S.bind T.S.down peak) ≡ true
cut = refl
double : T.tour (T.tour start) ≡ start
double = refl
restored : T.ascend (T.tour start) ≡ peak
restored = refl
restored-twice : T.ascend (T.tour (T.tour start)) ≡ peak
restored-twice = refl
