{-# OPTIONS --safe --cubical #-}
module PGASupportJourney where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import Agda.Builtin.Equality
open import Agda.Builtin.Int using (Int; pos; negsuc)
open import Agda.Builtin.Nat using (Nat; zero; suc)
import ReflectedPGACarrier as C
import PGAMarkedReflection as M
import PGABoundaryReadback as B
open M using (Point; pt; _+_; _-_; _*_; same; contains; all)

-- A placement for the free birth. It is NOT a frame extracted from an empty set.
-- Later moves get their mark from the current state, not from this placement.
record BirthFrame : Set where
  constructor frame
  field origin tip : Point
        leftHand : Bool

-- t = p + (i (q-p) + j quarterTurn(q-p))/2. Use homogeneous
-- coordinates; halve even representatives only to keep unary arithmetic small.
halfN : Nat → Maybe Nat
halfN zero = just 0
halfN (suc zero) = nothing
halfN (suc (suc n)) with halfN n
... | just k = just (suc k)
... | nothing = nothing
half : Int → Maybe Int
half (pos n) with halfN n
... | just k = just (pos k)
... | nothing = nothing
half (negsuc n) with halfN (suc n)
... | just k = just (C.neg (pos k))
... | nothing = nothing
reduce : Int → Int → Int → Point
reduce x y w with half x | half y | half w
... | just i | just j | just k = pt i j k
... | _ | _ | _ = pt x y w
local : Bool → Point → Point → Nat → Nat → Point
local hand p q i j = reduce (two * Point.x p * Point.w q + pos i * dx - signed * dy)
                            (two * Point.y p * Point.w q + pos i * dy + signed * dx)
                            (two * Point.w p * Point.w q) where
  two = pos 2
  dx = B.dx p q
  dy = B.dy p q
  signed = sign hand (pos j) where
    sign : Bool → Int → Int
    sign true z = z
    sign false z = C.neg z

data Mark : Set where
  bare : Mark
  arc : Point → Point → Mark
record State : Set where
  constructor state
  field mark : Mark
        sites : List Point

unique : List Point → List Point
unique [] = []
unique (z ∷ zs) with contains zs z
... | true = unique zs
... | false = z ∷ unique zs

-- No level counter, inverse history, peak table, or site alignment in the moves.
-- Nothing means that the move does not apply (includes terminal cases).
module Moves (birth : BirthFrame) where
  open BirthFrame birth
  up down : State → Maybe State
  up (state bare []) = just (state bare (origin ∷ []))
  up (state bare (x ∷ [])) with same x origin | same x tip
  ... | true | false = just (state (arc x tip) (x ∷ tip ∷ []))
  ... | _ | _ = nothing
  up (state bare _) = nothing
  up (state (arc p q) xs) with same p q | C.and (contains xs p) (contains xs q)
  ... | false | true with all (contains (p ∷ q ∷ [])) xs
  ...   | true = just (state (arc p q) (p ∷ q ∷ local leftHand p q 2 1 ∷ local leftHand p q 1 2 ∷ local leftHand p q 0 2 ∷ []))
  ...   | false with B.read p q xs
  ...     | nothing = nothing
  ...     | just rest with all (contains (p ∷ q ∷ rest)) xs
  ...       | true = just (state (arc p q) (unique (B.up p q rest)))
  ...       | false = nothing
  up (state (arc p q) xs) | _ | _ = nothing
  down (state bare (_ ∷ [])) = just (state bare [])
  down (state bare _) = nothing
  down (state (arc p q) xs) with same p q | C.and (contains xs p) (contains xs q)
  ... | false | true with all (contains (p ∷ q ∷ [])) xs
  ...   | true = just (state bare (p ∷ []))
  ...   | false with B.read p q xs
  ...     | nothing = nothing
  ...     | just rest with all (contains (p ∷ q ∷ rest)) xs
  ...       | true = just (state (arc p q) (p ∷ q ∷ []))
  ...       | false = just (state (arc p q) (p ∷ q ∷ rest))
  down (state (arc p q) xs) | _ | _ = nothing

-- A certificate checks every move and BOTH terminal conditions; merely
-- returning to an empty state after an unspecified number of moves is not enough.
empty = state bare []
record Journey (f : BirthFrame) : Set where
  module T = Moves f
  field one pair pent peak : State
        step1 : T.up empty ≡ just one
        step2 : T.up one ≡ just pair
        step3 : T.up pair ≡ just pent
        step4 : T.up pent ≡ just peak
        top : T.up peak ≡ nothing
        cut4 : T.down peak ≡ just pent
        cut3 : T.down pent ≡ just pair
        cut2 : T.down pair ≡ just one
        cut1 : T.down one ≡ just empty
        bottom : T.down empty ≡ nothing

frame₀ = frame M.p M.q true
run : Journey frame₀
run = record { one = state bare (M.p ∷ []) ; pair = state (arc M.p M.q) (M.p ∷ M.q ∷ [])
             ; pent = state (arc M.p M.q) (M.p ∷ M.q ∷ M.rest)
             ; peak = state (arc M.p M.q) (unique (B.up M.p M.q M.rest))
             ; step1 = refl ; step2 = refl ; step3 = refl ; step4 = refl ; top = refl
             ; cut4 = refl ; cut3 = refl ; cut2 = refl ; cut1 = refl ; bottom = refl }

bind : Maybe State → (State → Maybe State) → Maybe State
bind nothing f = nothing
bind (just s) f = f s

module Twice {f : BirthFrame} (j : Journey f) where
  open Journey j
  open Moves f
  four : (State → Maybe State) → Maybe State → Maybe State
  four g s = bind (bind (bind (bind s g) g) g) g
  tour : Maybe State → Maybe State
  tour s = four down (four up s)
  once : tour (just empty) ≡ just empty
  once = link down (link down (link down (link down (link up (link up (link up step1 step2) step3) step4) cut4) cut3) cut2) cut1
    where
    link : ∀ (g : State → Maybe State) {m x y} → m ≡ just x → g x ≡ just y → bind m g ≡ just y
    link g refl e = e
  twice : tour (tour (just empty)) ≡ just empty
  twice rewrite once = once

support-double = Twice.twice run
length : ∀ {A : Set} → List A → Nat
length [] = zero
length (_ ∷ xs) = suc (length xs)
seventeen : length (State.sites (Journey.peak run)) ≡ 17
seventeen = refl

-- Opposite handedness and a vertical mark; unchanged move definitions.
frame₁ = frame B.p′ B.q′ false
run₁ : Journey frame₁
run₁ = record { one = state bare (B.p′ ∷ []) ; pair = state (arc B.p′ B.q′) (B.p′ ∷ B.q′ ∷ [])
              ; pent = state (arc B.p′ B.q′) (B.p′ ∷ B.q′ ∷ B.rest′)
              ; peak = state (arc B.p′ B.q′) (unique (B.up B.p′ B.q′ B.rest′))
              ; step1 = refl ; step2 = refl ; step3 = refl ; step4 = refl ; top = refl
              ; cut4 = refl ; cut3 = refl ; cut2 = refl ; cut1 = refl ; bottom = refl }
moved-support-double = Twice.twice run₁
