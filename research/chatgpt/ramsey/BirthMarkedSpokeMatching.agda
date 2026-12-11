{-# OPTIONS --cubical --safe #-}
module BirthMarkedSpokeMatching where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import PentagonForwardMark
import ConeHistoryEight as H
import CompletedPivotFrame as F
import PairForwardSeed as P

-- On the square boundary retain only its corner/spoke birth flags.
oldSlot : ∀ {X} → Slot X → Bool
oldSlot (retained _) = true
oldSlot _ = false
adj : Direction → Direction → Bool
adj i j = P.or (H.eq (H.next i) j) (H.eq (H.next j) i)

-- The marked corner is the retained root. Select its retained neighbor
-- (the other neighbor is fresh), pair their spokes, then pair the rest.
side : ∀ {X} → Four (Slot X) → Direction → Direction → Bool
side f root i = P.or (H.eq root i) (P.and (adj root i) (oldSlot (Four.corners f i)))
join : ∀ {X} → Four (Slot X) → Direction → Direction → Direction → Bool
join f root i j = P.and (adj i j) (P.iff (side f root i) (side f root j))

readMate : ∀ {X} (p : Walk X) i j → join (square p) north i j ≡ H.eq (F.mate i) j
readMate p north north = refl
readMate p north east = refl
readMate p north south = refl
readMate p north west = refl
readMate p east north = refl
readMate p east east = refl
readMate p east south = refl
readMate p east west = refl
readMate p south north = refl
readMate p south east = refl
readMate p south south = refl
readMate p south west = refl
readMate p west north = refl
readMate p west east = refl
readMate p west south = refl
readMate p west west = refl

-- Forget the root. Reflection preserves adjacency and both kinds of birth
-- flags but interchanges the two choices of matching.
mirror : Direction → Direction
mirror north = south
mirror south = north
mirror east = east
mirror west = west
allD : (Direction → Bool) → Bool
allD f = P.and (f north) (P.and (f east) (P.and (f south) (f west)))
flags : ∀ {X} (p : Walk X) → allD (λ i → P.and
  (P.iff (oldSlot (Four.corners (square p) i)) (oldSlot (Four.corners (square p) (mirror i))))
  (P.iff (oldSlot (Four.spokes (square p) i)) (oldSlot (Four.spokes (square p) (mirror i))))) ≡ true
flags p = refl
incidence : ∀ {X} (p : Walk X) → allD (λ i → allD (λ j → P.and
  (P.iff (adj i j) (adj (mirror i) (mirror j)))
  (P.iff (join (square p) north i j) (join (square p) south (mirror i) (mirror j))))) ≡ true
incidence p = refl
oppositeChoice : ∀ {X} (p : Walk X) → join (square p) south north east ≡ false
oppositeChoice p = refl
