{-# OPTIONS --cubical --safe #-}
module PentagonForwardMarkCheck where

open import Agda.Builtin.Cubical.Path using (_≡_)
open import Agda.Builtin.Nat using (Nat)
open import PentagonForwardMark
open import MarkedTransportSquare using (T)

-- Independent audit: interpret the constructor's allocation roles in the
-- existing labeled witness, then compare with its ambient permutation.
label : Slot Nat → Nat
label (retained n) = n
label lastSpoke = 5
label extraCorner = 6
label extraSpoke = 7
label (afterSpoke north) = 8
label (afterSpoke east) = 10
label (afterSpoke south) = 12
label (afterSpoke west) = 14

mapWalk : ∀ {X Y : Set} → (X → Y) → Walk X → Walk Y
mapWalk f (walk a b c d e) = walk (f a) (f b) (f c) (f d) (f e)
source = walk 0 1 4 2 3
orderedMark : mapWalk label (forward source) ≡ mapWalk T source
orderedMark _ = mapWalk T source

cornersAgree : (d : Direction) → label (Four.corners (advance (square source)) d) ≡ T (label (Four.corners (square source) d))
cornersAgree north _ = 1
cornersAgree east _ = 7
cornersAgree south _ = 4
cornersAgree west _ = 5
spokesAgree : (d : Direction) → label (Four.spokes (advance (square source)) d) ≡ T (label (Four.spokes (square source) d))
spokesAgree north _ = 8
spokesAgree east _ = 10
spokesAgree south _ = 12
spokesAgree west _ = 14
