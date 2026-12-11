{-# OPTIONS --cubical --safe #-}
module TipBankContinuation where

import SewnCornerSpoke as S
import MarkedRimPanel as M
import OpenedBoundaryBank as O
import SharedBoundaryFill as U
import PairForwardSeed as P
open import PathHubBankObstruction using (same)
open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Equality
open import PentagonForwardMark using (north)
import ConeHistoryEight as H

eq : S.Site → S.Site → Bool
eq S.pole S.pole = true
eq (S.first x) (S.first y) = same x y
eq (S.second x) (S.second y) = same x y
eq _ _ = false
filter : ∀ {X : Set} → (X → Bool) → List X → List X
filter f [] = []
filter f (x ∷ xs) with f x
... | true = x ∷ filter f xs
... | false = filter f xs

-- Orient x -> y. Inside y's red neighborhood, x's fork edge is
-- recognized by two square detours with distinct first steps.
module At (x y : S.Site) where
  bank = filter (M.edge y) S.sites
  module Local = U.Fill eq M.edge (O.every bank) (λ z → z)
  candidates = filter (Local.fork x) bank

-- Reject any branch, early return, omitted role or wrong closing mark.
-- Successors are computed, not supplied as a list of expected sites.
root = S.pole
tip = S.first (H.c north)
member : S.Site → List S.Site → Bool
member x xs = S.not (O.every xs (λ y → S.not (eq x y)))
tour : List S.Site → S.Site → S.Site → List S.Site → Bool
tour [] x y seen = P.and (eq x root) (P.and (eq y tip) (O.every S.sites (λ z → member z seen)))
tour (_ ∷ fuel) x y seen with member x seen | At.candidates x y
... | false | z ∷ [] = tour fuel y z (x ∷ seen)
... | _ | _ = false
returns : tour S.sites root tip [] ≡ true
returns = refl
