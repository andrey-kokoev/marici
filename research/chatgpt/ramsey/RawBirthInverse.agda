{-# OPTIONS --cubical --safe #-}
module RawBirthInverse where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Equality
open import IsolatedGraphMove
import BlindMarkedJourney as J
import RetainedEdgeJourney as R
import RawPentagonInverse as Laws
import SecondBirthLink as B
import ConeBirthHistory as H
import SewnCornerSpoke as S
open Laws using (Restores)
import LiveGraphIso as I
open import LiveGraphIsoChecks using (verified; Hit; yes)
open import Agda.Builtin.Maybe

-- Direct computation in each birth domain; neither theorem assumes a
-- successful reverse move. Carrier names may differ after restriction.
emptyUndo : ∀ {X} e r → let g = J.graph X e r [] J.bare in Restores g (R.down J.single)
emptyUndo e r = record { f = λ () ; inv = λ () ; left = λ () ; right = λ () ; markKind = refl ; marks = λ () ; edges = λ () }
module One {X : Set} (e r : X → X → Bool) (x : X) where
  g = J.graph X e r (x ∷ []) J.bare
  module New = J.Birth e x
  cut = J.graph (H.Add X) New.eq′ (λ i j → S.not (New.eq′ i j)) (H.old x ∷ []) J.bare
  startOK : e x x ≡ true → J.View.valid New.start ≡ true
  startOK h rewrite h | h = refl
  readCut : e x x ≡ true → R.rawDown New.start ≡ J.to cut
  readCut h rewrite h | h = refl
  module Next = J.Birth New.eq′ (H.old x)
  grows : e x x ≡ true → R.up cut ≡ J.to Next.start
  grows h rewrite h = refl
  -- The checked zip pairs the old roots and the fresh tips, with no
  -- assumption about names outside these two positions.
  zip : ∀ {A B : Set} {a b : A} {u v : B} → Slot (a ∷ b ∷ []) → Slot (u ∷ v ∷ [])
  zip {a = a} {b} {u} {v} = get (I.all {xs = a ∷ b ∷ []} (I.zipSlot (u ∷ v ∷ []))) where
    get : Maybe (Slot (a ∷ b ∷ []) → Slot (u ∷ v ∷ [])) → Slot (a ∷ b ∷ []) → Slot (u ∷ v ∷ [])
    get (just f) = f
    get nothing = λ _ → here
  maps : Iso New.start Next.start
  maps = record { f = zip ; inv = zip ; left = λ { here → refl ; (there here) → refl } ; right = λ { here → refl ; (there here) → refl }
    ; markKind = refl ; marks = λ { here → refl ; (there here) → refl }
    ; edges = λ { here here → refl ; here (there here) → refl ; (there here) here → refl ; (there here) (there here) → refl } }
  agrees : J.match New.start Next.start ≡ true
  agrees with I.try New.start Next.start (I.zipSlot (J.Graph.sites Next.start)) (I.zipSlot (J.Graph.sites New.start)) | direct where
    direct : Hit (I.try New.start Next.start (I.zipSlot (J.Graph.sites Next.start)) (I.zipSlot (J.Graph.sites New.start)))
    direct = verified maps
  ... | just _ | yes = refl
  returned : e x x ≡ true → R.down New.start ≡ J.to cut
  returned h rewrite startOK h | readCut h | grows h | agrees = refl
  undo : e x x ≡ true → r x x ≡ false → Restores g (R.down New.start)
  undo ok loop rewrite returned ok = compose (reverseIso (B.singleIso _ _ _ noLoop)) (B.singleIso e r x loop) where
    noLoop : S.not (e x x) ≡ false
    noLoop rewrite ok = refl

birthUndo : ∀ {X} (e r : X → X → Bool) vs h → R.up (J.graph X e r vs J.bare) ≡ J.to h → Restores (J.graph X e r vs J.bare) (R.down h)
birthUndo e r [] _ refl = emptyUndo e r
birthUndo e r (x ∷ []) h p with e x x in ok | r x x in loop
... | false | _ = B.dead p
... | true | true = B.dead p
... | true | false with p
...   | refl = One.undo e r x ok loop
birthUndo e r (x ∷ y ∷ ys) h p with J.View.valid (J.graph _ e r (x ∷ y ∷ ys) J.bare)
... | true = B.dead p
... | false = B.dead p

-- Boundary regression tests belong with the graph adapter, not the
-- slot algebra that the adapter imports.
import PairForwardSeed as P
import OpenedBoundaryBank as O
extension : J.Graph → Bool
extension (J.graph _ eq edge vs (J.arc a b)) = S.not (O.every vs (λ x → S.not (P.and (S.not (eq a x)) (edge b x))))
extension (J.graph _ _ _ _ J.bare) = false
birthBoundary : extension R.birthPair ≡ false
birthBoundary = refl
recoveredBoundary : extension R.pair ≡ false
recoveredBoundary = refl
firstGrown : extension R.birthPent ≡ true
firstGrown = refl
lastGrown : extension R.peak ≡ true
lastGrown = refl
