{-# OPTIONS --cubical --safe #-}
module UniformPartner where

open import Forecast
open import Continuation using (module PartnerTest)
open import FaceGrowth using (Inside; Face; fill; member; largest)
open Both

module Responses {n} (r : Rule) (g : Graph n) (x : Row n) where
  open PartnerTest r g x using (Partner; Shared)
  module Side = Update.Side r g x

  -- w contains all agreements with x that y has, of either color.
  Dominates : Row n → Row n → Set
  Dominates w y = ∀ i c → same c (x i) → same c (y i) → same c (w i)

  transfer : ∀ w y → Dominates w y → ∀ c → Shared c y → Shared c w
  transfer w y dom c = Insert.mapP (Edge g c) All (step (r c))
    {Side.L c y} {Side.L c w} (λ i p → both (dom i c (snd p) (fst p)) (snd p))

  module Domain (P : Row n → Set) where
    Adaptive = ∀ y → P y → Pick Color (λ c → Partner c y)
    Uniform = Pick Color (λ c → ∀ y → P y → Partner c y)

    relax : Uniform → Adaptive
    relax (pick c works) y py = pick c (works y py)

    -- Read the response at one greatest row. No decision procedure needed.
    uniform : ∀ w → P w → (∀ y → P y → Dominates w y) → Adaptive → Uniform
    uniform w pw top answers with answers w pw
    ... | pick c best = pick c (λ y py → both (passes y py)
      (λ q → snd best (transfer w y (top y py) c q))) where
      passes : ∀ y → P y → Pass r g y
      passes y py with answers y py
      ... | pick _ p = fst p

  module Cube (z m : Row n) where
    open Domain (Inside z m) public
    match : Row n
    match i = fill (x i) (m i) (z i)
    fits : Inside z m match
    fits i = member (x i) (m i) (z i)
    top : ∀ y → Inside z m y → Dominates match y
    top y fit i c = agree (x i) c where
      agree : ∀ d k → same k d → same k (y i) → same k (fill d (m i) (z i))
      agree Y Y _ = largest Y (m i) (z i) (y i) (fit i)
      agree N N _ = largest N (m i) (z i) (y i) (fit i)
      agree Y N ()
      agree N Y ()

    exchange : Adaptive → Uniform
    exchange = uniform match fits top

    -- With old legality supplied, the whole universal test reduces to match.
    liftColor : Face r g z m → ∀ c → Partner c match → ∀ y → Inside z m y → Partner c y
    liftColor face c p y fit = both (face y fit) (λ q → snd p (transfer match y (top y fit) c q))
