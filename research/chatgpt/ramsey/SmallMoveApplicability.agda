{-# OPTIONS --cubical --safe #-}
module SmallMoveApplicability where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
import BlindMarkedJourney as J
import RetainedEdgeJourney as R
import PairForwardSeed as P
import OpenedBoundaryBank as O
import SecondBirthLink as B
import RawBirthInverse as Birth
import PairGrowthApplicability as PairGrowth
open import IsolatedGraphMove using (Iso; reverseIso)
import LiveGraphIso as I
open import LiveGraphIsoChecks using (verified; Hit; yes)
open import Agda.Builtin.Maybe

-- These premises describe input data, not the result of a move.
module Bare {X : Set} (eq edge : X → X → Bool) where
  empty = J.graph X eq edge [] J.bare
  growEmpty : R.up empty ≡ J.to J.single
  growEmpty = refl
  cutEmpty : R.down empty ≡ J.stop
  cutEmpty = refl
  module Single (x : X) (same : eq x x ≡ true) (loopless : edge x x ≡ false) where
    g = J.graph X eq edge (x ∷ []) J.bare
    grow : R.up g ≡ J.to (J.Birth.start eq x)
    grow rewrite same | loopless = refl
    zip : ∀ {A B : Set} (a : A) (b : B) → I.Slot (a ∷ []) → I.Slot (b ∷ [])
    zip a b with I.all {xs = a ∷ []} (I.zipSlot (b ∷ []))
    ... | just f = f
    ... | nothing = λ _ → I.here
    zipIso : Iso g J.single
    zipIso = record { f = zip x _ ; inv = zip _ x
      ; left = λ { I.here → refl } ; right = λ { I.here → refl } ; markKind = refl ; marks = λ { I.here → refl } ; edges = λ { I.here I.here → loopless } }
    matches : J.match g J.single ≡ true
    matches with I.try g J.single (I.zipSlot (J.Graph.sites J.single)) (I.zipSlot (x ∷ [])) | direct where
      direct : Hit (I.try g J.single (I.zipSlot (J.Graph.sites J.single)) (I.zipSlot (x ∷ [])))
      direct = verified zipIso
    ... | just _ | yes = refl
    ok : J.View.valid g ≡ true
    ok rewrite same | loopless = refl
    cut : R.down g ≡ J.to J.origin
    cut rewrite ok | matches = refl
    pairClass : Iso R.birthPair (J.Birth.start eq x)
    pairClass = B.birthIso eq x same

-- Insert at every cut, including the two ends. Recursion on the tail
-- gives both orders of a pair and all 120 orders of a pentagon.
map : ∀ {A B : Set} → (A → B) → List A → List B
map f [] = []
map f (x ∷ xs) = f x ∷ map f xs
insert : ∀ {A : Set} → A → List A → List (List A)
insert x [] = (x ∷ []) ∷ []
insert x (y ∷ ys) = (x ∷ y ∷ ys) ∷ map (λ zs → y ∷ zs) (insert x ys)
orders : ∀ {A : Set} → List A → (List A → Bool) → Bool
orders [] p = p []
orders (x ∷ xs) p = orders xs (λ ys → O.every (insert x ys) p)

arrives : J.Graph → J.Move → Bool
arrives g (J.to h) = J.match g h
arrives g _ = false
module Cycle where
  open P using (p0; p1; p2; p3; p4; eq)
  edge : P.Pos → P.Pos → Bool
  edge i j = P.edge (P.at i) (P.at j)
  g : List P.Pos → J.Graph
  g xs = J.graph P.Pos eq edge xs (J.arc p0 p1)
  pair = p0 ∷ p1 ∷ []
  pent = p0 ∷ p1 ∷ p2 ∷ p3 ∷ p4 ∷ []
  pairMoves : orders pair (λ xs → P.and (arrives J.single (R.down (g xs))) (arrives R.birthPent (R.up (g xs)))) ≡ true
  pairMoves = refl
  checkArc : P.Pos → P.Pos → Bool
  checkArc a b = orders pent (λ xs → arrives R.birthPair (R.down (J.graph P.Pos eq edge xs (J.arc a b))))
  -- Each edge of the cycle occurs in both directions. The list order
  -- and the mark direction vary independently.
  pentCuts : P.all (λ a → P.and (checkArc a (P.next a)) (checkArc (P.next a) a)) ≡ true
  pentCuts = refl

-- The mark uses two external names. They select two live sites but
-- have no reflexive equality outside the live list. A cut must keep
-- the selected live root, not its external name.
module External where
  data Name : Set where a b x y : Name
  eq edge : Name → Name → Bool
  eq a x = true
  eq x a = true
  eq b y = true
  eq y b = true
  eq x x = true
  eq y y = true
  eq _ _ = false
  left : Name → Bool
  left a = true
  left x = true
  left _ = false
  edge i j with left i | left j
  ... | true | false = true
  ... | false | true = true
  ... | _ | _ = false
  g = J.graph Name eq edge (y ∷ x ∷ []) (J.arc a b)
  valid : J.View.valid g ≡ true
  valid = refl
  cut : R.down g ≡ J.to (J.graph Name eq edge (x ∷ []) J.bare)
  cut = refl
  grow : arrives R.birthPent (R.up g) ≡ true
  grow = refl

-- Distinct external mark names can also select sites of a pentagon.
-- Exercise the reader alignment (the live list is not in walk order).
module ExternalPentagon where
  data Name : Set where site : P.Pos → Name ; root tip : Name
  key : Name → P.Pos
  key (site p) = p
  key root = P.p0
  key tip = P.p1
  eq : Name → Name → Bool
  eq (site p) n = P.eq p (key n)
  eq n (site p) = P.eq (key n) p
  eq _ _ = false
  edge : Name → Name → Bool
  edge i j = Cycle.edge (key i) (key j)
  g = J.graph Name eq edge (map site (P.p3 ∷ P.p2 ∷ P.p1 ∷ P.p4 ∷ P.p0 ∷ [])) (J.arc root tip)
  valid : J.View.valid g ≡ true
  valid = refl
  cut : arrives R.birthPair (R.down g) ≡ true
  cut = refl
