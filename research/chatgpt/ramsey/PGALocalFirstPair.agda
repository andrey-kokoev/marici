{-# OPTIONS --safe --cubical #-}
module PGALocalFirstPair where

-- First-pair instance of the same trace kernel as the grid proof.
import PGALocalTrace as T
open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import Agda.Builtin.Equality
import PGALocalStripCheck as B
import PGAMarkedReflection as M
import PGAInheritedRelation as I
open import PGAObservedGrid using (two; three)
open import PGAMonotoneGridJourney using (Path; start; east; north)
open import PGALocalPathExecution using (Axis; E; N)
open B.L.W using (State; bare; arc; state; blank)

-- Only at the first extension of a singleton. Before either axis moves
-- the absolute bounds are [2,2]. N leaves a yes-pair forbidden; E
-- leaves a no-pair forbidden. These are not interior color rules.
forced : Axis → I.Evidence
forced E = I.yes
forced N = I.no

Input = Maybe State
-- Three single-field writes, with a separate executable inverse for each.
appendTip cutTip setMark clearMark : Input → Input
appendTip (just (state bare (x ∷ []) e)) with M.same x M.q
... | false = just (state bare (x ∷ M.q ∷ []) e)
... | true = nothing
appendTip _ = nothing
cutTip (just (state bare (x ∷ y ∷ []) e)) with M.same y M.q
... | true = just (state bare (x ∷ []) e)
... | false = nothing
cutTip _ = nothing
setMark (just (state bare (x ∷ y ∷ []) e)) = just (state (arc x y) (x ∷ y ∷ []) e)
setMark _ = nothing
clearMark (just (state (arc p q) (x ∷ y ∷ []) e)) with M.same p x | M.same q y
... | true | true = just (state bare (x ∷ y ∷ []) e)
... | _ | _ = nothing
clearMark _ = nothing

-- The source relation is globally blank, not just blank on the two
-- sites. Proved below for every incoming path. The reverse may thus
-- restore blank, even at queries not represented by a live pair.
-- Leave observations on retained sites unchanged, including queries
-- represented by different homogeneous coordinates for an old site.
pairWith : I.Evidence → M.Point → M.Point → B.L.W.Rel → B.L.W.Rel
pairWith c x y e u v with B.L.W.G.has (x ∷ []) u | B.L.W.G.has (x ∷ []) v
... | true | true = e u v
... | _ | _ = B.L.observe (x ∷ y ∷ []) c u v
observePair : Axis → M.Point → M.Point → B.L.W.Rel → B.L.W.Rel
observePair a = pairWith (forced a)
paint erase : Axis → Input → Input
paint a (just (state (arc p q) xs@(x ∷ y ∷ []) e)) with I.sameE (e p q) I.missing
... | true = just (state (arc p q) xs (observePair a x y e))
... | false = nothing
paint _ _ = nothing
erase a (just (state (arc p q) xs@(x ∷ y ∷ []) e)) with I.sameE (e p q) (forced a)
... | true = just (state (arc p q) xs blank)
... | false = nothing
erase _ _ = nothing
data Edit : Set where
  add cut mark unmark : Edit
  writeColor clearColor : Axis → Edit
run : Edit → Input → Input
run add = appendTip
run cut = cutTip
run mark = setMark
run unmark = clearMark
run (writeColor a) = paint a
run (clearColor a) = erase a
inv : Edit → Edit
inv add = cut
inv cut = add
inv mark = unmark
inv unmark = mark
inv (writeColor a) = clearColor a
inv (clearColor a) = writeColor a

parent = just (state bare (M.p ∷ []) blank)
incoming : (p : Path 1 1) → B.L.up p B.begin ≡ parent
incoming (east (north start)) = refl
incoming (north (east start)) = refl
s₁ = appendTip parent
s₂ = setMark s₁
cut-ok : cutTip s₁ ≡ parent
cut-ok = refl
unmark-ok : clearMark s₂ ≡ s₁
unmark-ok = refl
erase-ok : ∀ a → erase a (paint a s₂) ≡ s₂
erase-ok E = refl
erase-ok N = refl
-- Admission, not the Boolean runtime guard, identifies the full operand.
-- In particular s₂ has blank evidence on ALL queries.
data Enabled : Edit → Input → Set where
  a+ : Enabled add parent
  a- : Enabled cut s₁
  m+ : Enabled mark s₁
  m- : Enabled unmark s₂
  c+ : ∀ a → Enabled (writeColor a) s₂
  c- : ∀ a → Enabled (clearColor a) (paint a s₂)
back : ∀ {a s} → Enabled a s → Enabled (inv a) (run a s)
back a+ = a-
back a- = a+
back m+ = m-
back m- = m+
back (c+ a) = c- a
back (c- a) rewrite erase-ok a = c+ a
undo : ∀ {a s} → Enabled a s → run (inv a) (run a s) ≡ s
undo a+ = cut-ok
undo m+ = unmark-ok
undo (c+ a) = erase-ok a
undo a- = refl
undo m- = refl
undo (c- a) rewrite erase-ok a = refl
module K = T.Kernel run inv Enabled back undo
forward reverse : Axis → K.Program
forward a = add ∷ mark ∷ writeColor a ∷ []
reverse a = clearColor a ∷ unmark ∷ cut ∷ []
push pull : Axis → Input → Input
push a = K.execute (forward a)
pull a = K.execute (reverse a)
admitted : ∀ a (p : Path 1 1) → K.Trace (forward a) (reverse a) (B.L.up p B.begin)
admitted a p rewrite incoming p = K.step a+ (K.step m+ (K.step (c+ a) K.end))
return-ok : ∀ a (p : Path 1 1) → pull a (push a (B.L.up p B.begin)) ≡ B.L.up p B.begin
return-ok a p = K.exact (admitted a p)

east-audit : (p : Path 1 1) → B.test three two (push E (B.L.up p B.begin)) ≡ true
east-audit p rewrite incoming p = refl
north-audit : (p : Path 1 1) → B.test two three (push N (B.L.up p B.begin)) ≡ true
north-audit p rewrite incoming p = refl
