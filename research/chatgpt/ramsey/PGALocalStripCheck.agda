{-# OPTIONS --safe --cubical #-}
module PGALocalStripCheck where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.Maybe
open import Agda.Builtin.Nat using (Nat; suc; zero)
open import PGAMonotoneGridJourney using (Path; start; east; north)
open import PGAObservedGrid using (module Test; two; four)
import PGALocalStrip as S
import PGAFrameAscentCheck as Ref
import PGAMarkedReflection as M

module L = S.Local Ref.chart M.p M.q true
module A = Test Ref.chart
begin = just L.W.start
-- Interleave the single cross-axis move at any of the four positions.
-- Each recursive constructor adds a move at the END of the path.
data Position : Set where first second third last : Position
vertical : Position → Path 1 3
vertical first = north (north (north (east start)))
vertical second = north (north (east (north start)))
vertical third = north (east (north (north start)))
vertical last = east (north (north (north start)))
swap : ∀ {i j} → Path i j → Path j i
swap start = start
swap (north p) = east (swap p)
swap (east p) = north (swap p)

test : ∀ i j → Maybe L.W.State → Bool
test i j nothing = false
test i j (just s) = A.check i j s
vertical-ok : ∀ k → test two four (L.up (vertical k) begin) ≡ true
vertical-ok first = refl
vertical-ok second = refl
vertical-ok third = refl
vertical-ok last = refl
horizontal-ok : ∀ k → test four two (L.up (swap (vertical k)) begin) ≡ true
horizontal-ok first = refl
horizontal-ok second = refl
horizontal-ok third = refl
horizontal-ok last = refl
back-v : ∀ k → L.tour (vertical k) begin ≡ begin
back-v first = refl
back-v second = refl
back-v third = refl
back-v last = refl
back-h : ∀ k → L.tour (swap (vertical k)) begin ≡ begin
back-h first = refl
back-h second = refl
back-h third = refl
back-h last = refl
-- Exact return to a NONEMPTY parent, including the relation function.
segment = north (north (east start))
cut-segment : L.step 1 2 (L.up (north segment) begin) ≡ L.up segment begin
cut-segment = refl
cut-swapped : L.step 2 1 (L.up (east (swap segment)) begin) ≡ L.up (swap segment) begin
cut-swapped = refl

-- Status of THIS partial executor. Either final axis move has target
-- increment counts (3,3), outside its strip domain.
no-final-step : ∀ t → L.step 3 3 t ≡ nothing
no-final-step nothing = refl
no-final-step (just _) = refl
no-peak : (p : Path 3 3) → L.up p begin ≡ nothing
no-peak (east p) = no-final-step (L.up p begin)
no-peak (north p) = no-final-step (L.up p begin)
audit-fails : (p : Path 3 3) → test four four (L.up p begin) ≡ false
audit-fails p rewrite no-peak p = refl
down-failure : ∀ {i j} (p : Path i j) → L.down p nothing ≡ nothing
down-failure start = refl
down-failure (east p) = down-failure p
down-failure (north p) = down-failure p
up-failure : ∀ {i j} (p : Path i j) → L.up p nothing ≡ nothing
up-failure start = refl
up-failure (east p) rewrite up-failure p = refl
up-failure (north p) rewrite up-failure p = refl
double-fails : (p q : Path 3 3) → L.tour q (L.tour p begin) ≡ nothing
double-fails p q rewrite no-peak p | down-failure p | up-failure q = down-failure q
