{-# OPTIONS --cubical --safe #-}
module PentagonForwardMark where

-- A directed edge fixes a walk on the source C5. Positions are relative
-- to this walk, not numerical labels in a particular realization.
record Walk (X : Set) : Set where
  constructor walk
  field root tip after opposite before : X
open Walk

data Direction : Set where north east south west : Direction
data Slot (X : Set) : Set where
  retained : X → Slot X
  extraSpoke : Slot X             -- spoke at the successor corner
  extraCorner lastSpoke : Slot X
  afterSpoke : Direction → Slot X -- fresh successor of each spoke

record Four (X : Set) : Set where
  constructor four
  field corners spokes : Direction → X
open Four

square : ∀ {X} → Walk X → Four (Slot X)
square p = four c u where
  c : Direction → _
  c north = retained (root p)
  c east = retained (before p)
  c south = retained (opposite p)
  c west = extraCorner
  u : Direction → _
  u north = retained (tip p)
  u east = extraSpoke
  u south = retained (after p)
  u west = lastSpoke

-- The local advance rule: each corner advances to its own spoke;
-- each spoke advances to a fresh position in the same sector.
advance : ∀ {X} → Four (Slot X) → Four (Slot X)
advance f = four (spokes f) afterSpoke

recover : ∀ {X} → Four X → Walk X
recover f = walk (corners f north) (spokes f north) (spokes f south)
                 (corners f south) (corners f east)

forward : ∀ {X} → Walk X → Walk (Slot X)
forward p = recover (advance (square p))
