{-# OPTIONS --cubical --safe #-}
module MarkedGraphReadback where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
import OpenedBoundaryBank as O
import SharedBoundaryFill as U
import TipBankContinuation as T
open import PairForwardSeed using (and; or; iff)
open import SewnCornerSpoke using (not)

module Reader {X : Set} (eq edge : X → X → Bool) (vs : List X) where
  member : X → List X → Bool
  member x xs = not (O.every xs (λ y → not (eq x y)))
  distinct : List X → Bool
  distinct [] = true
  distinct (x ∷ xs) = and (not (member x xs)) (distinct xs)
  complete : List X → Bool
  complete xs = and (distinct xs) (and (O.every vs (λ x → member x xs)) (O.every xs (λ x → member x vs)))
  simple = and (distinct vs) (O.every vs (λ x → and (eq x x) (and (not (edge x x))
    (O.every vs (λ y → and (iff (eq x y) (eq y x)) (iff (edge x y) (edge y x)))))))
  -- A marked representative must have the row and column of its live slot.
  represented : X → Bool
  represented x with T.filter (eq x) vs
  ... | y ∷ [] = O.every vs (λ z → and (iff (eq x z) (eq z x))
                      (and (iff (edge x z) (edge y z)) (iff (edge z x) (edge z y))))
  ... | _ = false
  resolved : X → X → Bool
  resolved a b with T.filter (eq a) vs | T.filter (eq b) vs
  ... | x ∷ [] | y ∷ [] = and (not (eq x y)) (edge x y)
  ... | _ | _ = false
  liveArc : X → X → Bool
  liveArc a b = and (represented a) (and (represented b) (and (not (eq a b)) (and (edge a b) (resolved a b))))

  module Tour (a b : X) where
    next : X → X → List X
    next x y = T.filter (F.fork x) bank where
      bank = T.filter (edge y) vs
      module F = U.Fill eq edge (O.every bank) (λ z → z)
    walk : List X → X → X → O.WalkResult X
    walk [] x y with and (eq a x) (eq b y)
    ... | true = O.done []
    ... | false = O.exhausted
    walk (_ ∷ fuel) x y with next x y
    ... | z ∷ [] = O.prepend x (walk fuel y z)
    ... | _ = O.branch
    opened = O.Open.opened eq edge vs a b
    checked : O.WalkResult X → O.WalkResult X
    checked (O.done xs) with complete xs
    ... | true = O.done xs
    ... | false = O.branch
    checked _ = O.branch
    read : O.WalkResult X
    read with checked (O.prepend a (O.prepend b opened))
    ... | O.done xs = O.done xs
    ... | _ = checked (walk vs a b)
  order = Tour.read
  -- Independent stop certificate: a fork-successor walk returns to the
  -- directed mark, visits every live site, and has no repeated site.
  closed : X → X → Bool
  closed a b = O.finished (Tour.checked a b (Tour.walk a b vs a b))
