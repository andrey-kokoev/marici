{-# OPTIONS --cubical --safe #-}
module BlindMarkedJourney where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Equality
open import Agda.Builtin.Nat using (Nat; zero; suc)
import FreeSingletonBirth as Z
import ConeBirthHistory as H
import FirstMarkedBirth as F
import OpenedBoundaryBank as O
import PairForwardSeed as P
import SewnCornerSpoke as S
import TipBankContinuation as T
import MarkedBirthRoundTrip as R
open import PairSeedReplay using (old; arm; hub)

open import Agda.Builtin.Maybe
import LiveGraphIso as I
import FlagAlignment as A
open I public using (Mark; Graph; graph; bare; arc)
open Graph
none : Z.Before → Z.Before → Bool
none ()
origin = graph Z.Before none none [] bare
import ReversibleSlotBirth as Slots
birthGraph : ∀ {X} → (X → X → Bool) → Slots.Slots X → Graph
birthGraph _ Slots.vacant = origin
birthGraph e (Slots.root x) = graph _ e (λ _ _ → false) (x ∷ []) bare
birthGraph e (Slots.marked x y _) = graph _ e (λ i j → S.not (e i j)) (x ∷ y ∷ []) (arc x y)
single = birthGraph (λ _ _ → true) (Slots.Filled.out (Slots.firstFill Z.born))

data Move : Set₁ where
  stop invalid : Move
  to : Graph → Move

import MarkedGraphReadback as M
noGrowth : Bool → Move
noGrowth true = stop
noGrowth false = invalid
module Live {X : Set} (same red : X → X → Bool) (xs : List X) (a b : X) where
  module G = O.Grow same red xs a b
  open G.O using (rest)
  path = b ∷ rest
  has : X → List X → Bool
  has x ys = S.not (O.every ys (λ y → S.not (same x y)))
  covers = O.every xs (λ x → P.or (same a x) (has x path))
  unique : List X → Bool
  unique [] = true
  unique (x ∷ ys) = P.and (S.not (has x ys)) (unique ys)
  -- Reuse Grow, including its bank and rim. Do not implement another fill.
  c = O.corner (O.here {xs = rest})
  s = O.spoke (O.here {xs = rest})
  outMark : Mark _
  outMark with G.Walk.rim c s
  ... | true = arc hub (arm c)
  ... | false = arc (old c) (old s)
  up : Move
  up with P.and (O.finished G.O.opened) (P.and covers (unique path))
  ... | true = to (graph _ (F.liftEq G.same) G.Walk.Output.edge (F.liftSites G.sites) outMark)
  ... | false = noGrowth (M.Reader.closed same red xs a b)

  module Read = R.Lower same red xs a b
  -- Return an induced restriction of the INPUT graph, not a stored graph.
  restrict : List X → Mark X → Move
  restrict ys m = to (graph X same red ys m)
  -- Reject a truncated or repeated walk. Every retained link, including
  -- the closing link, must agree with the cycle before accepting the cut.
  -- Directed successor in the list, with wraparound.
  adj : X → X → X → X → List X → Bool
  adj first prev i j [] = P.and (same i prev) (same j first)
  adj first prev i j (z ∷ zs) = P.or (P.and (same i prev) (same j z)) (adj first z i j zs)
  cut : X → X → List X → Move
  cut x y zs with P.and (unique vs) (O.every vs (λ i → O.every vs (λ j → P.iff (red i j) (P.or (next i j) (next j i)))))
    where
    vs = x ∷ y ∷ zs
    next : X → X → Bool
    next i j = adj x x i j (y ∷ zs)
  ... | true = restrict (x ∷ y ∷ zs) (arc x y)
  ... | false = invalid
  down : Move
  down with T.filter (Read.Outside.fork a) Read.headBank
  ... | prev ∷ [] with Read.walk Read.bank prev b
  ...   | O.done (x ∷ y ∷ zs) = cut x y zs
  ...   | _ = invalid
  down | [] with P.and (O.finished G.O.opened) (P.and covers (unique path)) | rest
  ... | true | [] = restrict (a ∷ []) bare
  ... | true | _ ∷ _ = restrict (a ∷ b ∷ []) (arc a b)
  ... | false | _ = invalid
  down | _ ∷ _ ∷ _ = invalid

-- The active sign is the birth edge's sign (FirstMarkedBirth.normalized).
-- Preserve the singleton itself when adding its fresh tip.
module Birth {X : Set} (same : X → X → Bool) (x : X) where
  eq′ : H.Add X → H.Add X → Bool
  eq′ (H.old i) (H.old j) = same i j
  eq′ H.fresh H.fresh = true
  eq′ _ _ = false
  fresh : Slots.Not (H.old x ≡ H.fresh)
  fresh ()
  start = birthGraph eq′ (Slots.Filled.out (Slots.secondFill (H.old x) H.fresh fresh))

unfill : ∀ {X} → (X → X → Bool) → Slots.Result X → Move
unfill _ Slots.stop = stop
unfill e (Slots.to s) = to (birthGraph e s)

bareDown : ∀ {X} → (X → X → Bool) → List X → Move
bareDown e [] = unfill e (Slots.back Slots.vacant)
bareDown e (x ∷ []) = unfill e (Slots.back (Slots.root x))
bareDown _ (_ ∷ _ ∷ _) = invalid

private
  grow propose : Graph → Move
  grow (graph _ _ _ [] bare) = to single
  grow (graph _ e _ (x ∷ []) bare) = to (Birth.start e x)
  grow (graph _ _ _ (_ ∷ _ ∷ _) bare) = invalid
  grow (graph _ e r xs (arc a b)) = Live.up e r xs a b
  propose (graph _ e _ xs bare) = bareDown e xs
  propose (graph _ e r xs (arc a b)) = Live.down e r xs a b

module View (g : Graph) where
  module V = M.Reader (eq g) (edge g) (sites g)
  valid : Bool
  valid with mark g
  ... | bare = V.simple
  ... | arc a b = P.and V.simple (V.liveArc a b)
  order : O.WalkResult (X g)
  order with mark g
  ... | bare = O.done (sites g)
  ... | arc a b = V.order a b

-- Orders start with the directed mark. Compare every sign, not site names.
orderedMatch : (g h : Graph) → Maybe (I.Iso g h)
orderedMatch g h with View.order g | View.order h
... | O.done xs | O.done ys = I.try g h (I.via g h xs ys) (I.via h g ys xs)
... | _ | _ = nothing

-- The live lists can already supply a bijection. Use it only if it
-- preserves BOTH marks and every edge. Otherwise read incidence order.
witness : (g h : Graph) → Maybe (I.Iso g h)
witness g h with I.try g h (I.zipSlot (sites h)) (I.zipSlot (sites g))
... | just p = just p
... | nothing with orderedMatch g h
...   | just p = just p
...   | nothing with A.align g h
...     | just p = just p
...     | nothing = A.by g h (A.color g) (A.color h)
match : (g h : Graph) → Bool
match g h with witness g h
... | just _ = true
... | nothing = false
matchSound : ∀ g h → match g h ≡ true → I.Iso g h
matchSound g h ok with witness g h
... | just p = p
... | nothing = impossible ok where
  impossible : false ≡ true → I.Iso g h
  impossible ()

forward backward : Graph → Move
forward g with View.valid g
... | true = grow g
... | false = invalid
backward g with View.valid g
... | false = invalid
... | true with propose g
...   | stop = stop
...   | invalid = invalid
...   | to h with forward h
...     | to rebuilt with match g rebuilt
...       | true = to h
...       | false = invalid
backward g | true | to h | _ = invalid

-- Fuel bounds the TEST only. Exhaustion is failure, not a successful stop.
data Trace : Set₁ where
  bad : Trace
  end : Graph → Trace
  visit : Graph → Trace → Trace
leg : Nat → (Graph → Move) → Graph → Trace
leg zero f g = bad
leg (suc n) f g with f g
... | invalid = bad
... | stop = end g
... | to h = visit g (leg n f h)
resume : (Graph → Move) → Trace → Trace
resume f bad = bad
resume f (end g) = leg 8 f g
resume f (visit _ t) = resume f t
up₁ = leg 8 forward origin
down₁ = resume backward up₁
up₂ = resume forward down₁
down₂ = resume backward up₂

-- All role names below this point are test oracles, never control inputs.
module Ref = F.Run true
peak = graph Ref.V (F.liftEq Ref.B.same) Ref.edge Ref.sites (arc hub (arm (O.corner O.here)))
sameOut : up₂ ≡ up₁
sameOut = refl
sameBack : down₂ ≡ down₁
sameBack = refl

-- The first return is the actual induced history, with its directed mark.
-- Using the same carrier here checks site identity as well as all edges.
sub : List Ref.V → Mark Ref.V → Graph
sub vs m = graph Ref.V (F.liftEq Ref.B.same) Ref.edge vs m
root = arm (O.corner (O.here {xs = Ref.B.O.rest}))
tip = arm (O.spoke (O.here {xs = Ref.B.O.rest}))
returnsHistory : down₁ ≡ visit peak (visit (sub R.expected (arc root tip))
  (visit (sub (root ∷ tip ∷ []) (arc root tip))
  (visit (sub (root ∷ []) bare) (end origin))))
returnsHistory = refl
