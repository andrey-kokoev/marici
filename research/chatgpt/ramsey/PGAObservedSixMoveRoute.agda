{-# OPTIONS --safe --cubical #-}
module PGAObservedSixMoveRoute where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import Agda.Builtin.Equality
open import PGAObservedGrid using (Level; one; two; three; four; module Test)
import PGAFrameAscentCheck as Ref
import PGAOffDiagonalDeduction as Middle
import PGAOffDiagonalFinish as End
import PGAObserved34Step as Seed

module W = Seed.W
module T = Test Ref.chart
bind = Ref.F.bind
-- Along [1,j] or [i,1] the extremal carrier is empty. The boundary
-- move is an identity only at the actual empty, unmarked support.
boundary : W.State → Maybe W.State
boundary s@(W.state W.bare [] _) = just s
boundary _ = nothing

begin = just W.start
rim = bind boundary begin
singleton = bind Ref.F.up rim
segment = bind Ref.F.up singleton
pent = bind Ref.F.up segment
eight = bind Middle.E.grow pent
peak = bind End.E.grow eight

-- A failed move must never pass an audit, even at an empty layer.
check : Level → Level → Maybe W.State → Bool
check _ _ nothing = false
check i j (just s) = T.check i j s

begin-ok : check one one begin ≡ true
begin-ok = refl
rim-E : check two one rim ≡ true
rim-E = refl
rim-N : check one two rim ≡ true
rim-N = refl
single-ok : check two two singleton ≡ true
single-ok = refl
segment-ok : check three two segment ≡ true
segment-ok = refl
pent-ok : check three three pent ≡ true
pent-ok = refl
eight-ok : check four three eight ≡ true
eight-ok = Middle.target-ok
peak-ok : check four four peak ≡ true
peak-ok = End.peak-ok

ascend descend : Maybe W.State → Maybe W.State
ascend s = bind End.E.grow (bind Middle.E.grow (bind Ref.F.up (bind Ref.F.up (bind Ref.F.up (bind boundary s)))))
descend s = bind boundary (bind Ref.F.down (bind Ref.F.down (bind Ref.F.down (bind Middle.E.cut (bind End.E.cut s)))))
tour : Maybe W.State → Maybe W.State
tour s = descend (ascend s)
return : tour begin ≡ begin
return = refl
double : tour (tour begin) ≡ begin
double = refl
restores : ascend (tour (tour begin)) ≡ peak
restores = refl
