{-# OPTIONS --safe --cubical #-}
module PGAPartialJourney where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Equality
open import Agda.Builtin.Maybe
import PGASupportJourney as J
import PGABoundaryReadback as B
import PGAMarkedReflection as M
import ReflectedPGACarrier as C
import PGAInheritedRelation as I
import PGARootProjection as P₀
open I using (Evidence; ev; missing; yes)
open J using (State; state; arc; bare)

record Carrier : Set where
  constructor carrier
  field support : State
        edge : I.G.Rel
blank : I.G.Rel
blank x y = missing
origin = carrier J.empty blank

-- Active and inactive cycle edges inherit the birth sign and its opposite.
cycleColor : Evidence → Evidence → Evidence
cycleColor e (ev true false) = e
cycleColor (ev r b) (ev false true) = ev b r
cycleColor _ _ = missing

module Moves (birth : J.BirthFrame) where
  module S = J.Moves birth
  liftUp : Carrier → Maybe State → Maybe Carrier
  liftUp c nothing = nothing
  liftUp c (just h@(state bare _)) = just (carrier h blank)
  liftUp (carrier (state bare _) _) (just h@(state (arc p q) xs)) = just (carrier h pair) where
    pair : I.G.Rel
    pair x y with C.or (C.and (M.same x p) (M.same y q)) (C.and (M.same y p) (M.same x q))
    ... | true = yes
    ... | false = missing
  liftUp (carrier (state (arc p q) xs) r) (just h@(state (arc _ _) ys)) with M.all (M.contains (p ∷ q ∷ [])) xs
  ... | true with B.read p q ys
  ...   | nothing = nothing
  ...   | just rest = just (carrier h (λ x y → cycleColor (r p q) (P.source x y))) where module P = I.Seed p q rest
  liftUp (carrier (state (arc p q) xs) r) (just h@(state (arc _ _) ys)) | false with B.read p q xs
  ... | nothing = nothing
  ... | just rest = just (carrier h K.relation) where module K = P₀.Chart p q rest r

  up : Carrier → Maybe Carrier
  up c = liftUp c (S.up (Carrier.support c))
  liftDown : I.G.Rel → Maybe State → Maybe Carrier
  liftDown r nothing = nothing
  liftDown r (just h@(state bare _)) = just (carrier h blank)
  liftDown r (just h@(state (arc _ _) xs)) = just (carrier h (I.restrict xs r))
  down : Carrier → Maybe Carrier
  down c = liftDown (Carrier.edge c) (S.down (Carrier.support c))

  bind : (Carrier → Maybe Carrier) → Maybe Carrier → Maybe Carrier
  bind f nothing = nothing
  bind f (just c) = f c
  four : (Carrier → Maybe Carrier) → Maybe Carrier → Maybe Carrier
  four f s = bind f (bind f (bind f (bind f s)))
  tour : Maybe Carrier → Maybe Carrier
  tour s = four down (four up s)

module T = Moves J.frame₀
peak = T.four T.up (just origin)

-- Check relations on the actual output, not on an independently painted peak.
check : I.G.Rel → List M.Point → Maybe Carrier → Bool
check r xs nothing = false
check r xs (just c) = I.agrees xs r (Carrier.edge c)
peak-agrees : check P₀.Peak.relation M.expected peak ≡ true
peak-agrees = refl
cut-agrees : check I.S.source I.seedSites (T.bind T.down peak) ≡ true
cut-agrees = refl
returned : T.tour (just origin) ≡ just origin
returned = refl
double : T.tour (T.tour (just origin)) ≡ just origin
double = refl
repeated-peak : check P₀.Peak.relation M.expected (T.four T.up (T.tour (just origin))) ≡ true
repeated-peak = peak-agrees
