{-# OPTIONS --cubical --safe #-}
module SmallTransitionLaws where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import IsolatedGraphMove
import BlindMarkedJourney as J
import RetainedEdgeJourney as R
import RawBirthInverse as Birth
import RawPentagonInverse as U
import PairGrowthApplicability as Grow
import PairCutApplicability as PC
import PentagonCutApplicability as QC
import PairPentagonLink as L
import SmallMoveApplicability as Tests

-- The premises name only the input class and its validity. Each result
-- supplies the computed move, a valid output in the next class, and the
-- result of applying the opposite public move to that same output.
record Leg (move back : J.Graph → J.Move) (g model : J.Graph) : Set₁ where
  constructor leg
  field out : J.Graph
        moved : move g ≡ J.to out
        valid : J.View.valid out ≡ true
        class : Iso model out
        restored : U.Restores g (back out)

Applies : (J.Graph → J.Move) → (J.Graph → J.Move) → J.Graph → J.Graph → Set₁
Applies move back before after = ∀ g → J.View.valid g ≡ true → Iso before g → Leg move back g after

up01 : Applies R.up R.down J.origin J.single
up01 (J.graph _ e r [] J.bare) _ _ = leg J.single refl refl (identity _) (Birth.emptyUndo e r)
up01 (J.graph _ _ _ [] (J.arc _ _)) _ i = absurd (badKind (Iso.markKind i))
up01 (J.graph _ _ _ (_ ∷ _) _) _ i = absurd (noSlot (Iso.inv i here))

record FromOne (g : J.Graph) : Set₁ where
  constructor both
  field cut : Leg R.down R.up g J.origin
        grow : Leg R.up R.down g R.birthPair
one : ∀ g → J.View.valid g ≡ true → Iso J.single g → FromOne g
one (J.graph _ _ _ [] _) _ i = absurd (noSlot (Iso.f i here))
one (J.graph _ _ _ (_ ∷ _ ∷ _) _) _ i = absurd (unthere (collide i here (there here)))
one (J.graph _ _ _ (_ ∷ []) (J.arc _ _)) _ i = absurd (badKind (Iso.markKind i))
one g@(J.graph _ e r (x ∷ []) J.bare) ok i = both (leg J.origin H.cut refl (identity _) (U.reverseUndo g _ H.cut))
  (leg _ H.grow (Birth.One.startOK e r x same) H.pairClass (Birth.One.undo e r x same loop)) where
  same = L.lAnd (e x x) (U.Source.rowOK e r (x ∷ []) x x ok here)
  loop = U.Source.simpleAt e r (x ∷ []) x x ok here
  module H = Tests.Bare.Single e r x same loop

down10 : Applies R.down R.up J.single J.origin
down10 g ok i = FromOne.cut (one g ok i)
up12 : Applies R.up R.down J.single R.birthPair
up12 g ok i = FromOne.grow (one g ok i)

cutValid : ∀ g h → R.down g ≡ J.to h → J.View.valid h ≡ true
cutValid g h p with R.up h in q | U.reverseUndo g h p
... | J.to _ | _ = L.upValid h q
... | J.stop | ()
... | J.invalid | ()
down21 : Applies R.down R.up R.birthPair J.single
down21 g ok i = leg source cut (cutValid g source cut) single restored where open PC.Cut (PC.cut g ok i)
up25 : Applies R.up R.down R.birthPair R.birthPent
up25 (J.graph _ _ _ _ J.bare) _ i = absurd (badKind (F.sym (Iso.markKind i))) where import FlagAlignmentComplete as F
up25 (J.graph X e r xs (J.arc a b)) ok i = leg _ grown refl (L.basePent {X}) (U.forwardUndo _ _ grown (reverseIso (L.basePent {X}))) where
  grown = Grow.Pair.Good.grows e r xs a b ok i
down52 : Applies R.down R.up R.birthPent R.birthPair
down52 g ok i = leg source cut (cutValid g source cut) pair restored where open QC.Cut (QC.cut g ok i)
