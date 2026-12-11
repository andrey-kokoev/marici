{-# OPTIONS --cubical --safe #-}
module SecondBirthLink where

open import Agda.Builtin.List
open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import IsolatedGraphMove
import BlindMarkedJourney as J
import RetainedEdgeJourney as R
import OpenedBoundaryBank as O
import FirstMarkedBirth as F
import PairForwardSeed as P
import IncidenceChoiceInvariant as C
open J using (Graph; graph; bare; arc; to)

dead : ∀ {ℓ} {A : Set ℓ} {h} → J.invalid ≡ to h → A
dead ()
stopped : ∀ {ℓ} {A : Set ℓ} {h} → J.stop ≡ to h → A
stopped ()
noGrowth : ∀ {ℓ} {A : Set ℓ} b {h} → J.noGrowth b ≡ to h → A
noGrowth true = stopped
noGrowth false = dead

singleIso : ∀ {X} (e r : X → X → Bool) x → r x x ≡ false → Iso J.single (graph X e r (x ∷ []) bare)
singleIso e r x h = record { f = λ _ → here ; inv = λ _ → here
  ; left = λ { here → refl } ; right = λ { here → refl }
  ; markKind = refl ; marks = λ _ → refl ; edges = λ { here here → C.sym h } }

copy₂ : ∀ {A B : Set} {a b : A} {x y : B} → Slot (a ∷ b ∷ []) → Slot (x ∷ y ∷ [])
copy₂ here = here
copy₂ (there here) = there here
birthIso : ∀ {X} (e : X → X → Bool) x → e x x ≡ true → Iso R.birthPair (J.Birth.start e x)
birthIso e x h = record { f = copy₂ ; inv = copy₂
  ; left = λ { here → refl ; (there here) → refl } ; right = λ { here → refl ; (there here) → refl }
  ; markKind = refl ; marks = λ { here → m ; (there here) → refl }
  ; edges = λ { here here → loop ; here (there here) → refl ; (there here) here → refl ; (there here) (there here) → refl } } where
  m : flag R.birthPair here ≡ flag (J.Birth.start e x) here
  m rewrite h = refl
  loop : sign R.birthPair here here ≡ sign (J.Birth.start e x) here here
  loop rewrite h = refl

singleUp : ∀ {g h} → Iso J.single g → R.up g ≡ to h → Iso R.birthPair h
singleUp {graph _ _ _ [] _} i _ = absurd (noSlot (Iso.f i here))
singleUp {graph _ _ _ (_ ∷ _ ∷ _) _} i _ = absurd (unthere (collide i here (there here)))
singleUp {graph _ _ _ (_ ∷ []) (arc _ _)} i _ = absurd (badKind (Iso.markKind i))
singleUp {graph _ e r (x ∷ []) bare} i p with e x x in he | r x x
... | false | _ = dead p
... | true | true = dead p
... | true | false = compose (birthIso e x he) (fromTo p)

-- An injection cannot send three distinct positions to two positions.
clash : (i j k : Pos R.birthPair) → (i ≡ j → Void) → (i ≡ k → Void) → (j ≡ k → Void) → Void
clash here here _ n _ _ = n refl
clash here (there here) here _ n _ = n refl
clash here (there here) (there here) _ _ n = n refl
clash (there here) (there here) _ n _ _ = n refl
clash (there here) here here _ _ n = n refl
clash (there here) here (there here) _ n _ = n refl
three : ∀ {X} {e r : X → X → Bool} {x y z xs m} → Iso (graph X e r (x ∷ y ∷ z ∷ xs) m) R.birthPair → Void
three {X} {x = x} {y} {z} {xs} i = clash (f here) (f (there here)) (f (there (there here)))
  (λ p → diff₁ (inj p)) (λ p → diff₂ (inj p)) (λ p → diff₃ (inj p)) where
  open Iso i
  inj : ∀ {a b} → f a ≡ f b → a ≡ b
  inj {a} {b} p = R.join (C.sym (left a)) (R.join (R.ap inv p) (left b))
  diff₁ : _≡_ {A = Slot (x ∷ y ∷ z ∷ xs)} here (there here) → Void
  diff₁ ()
  diff₂ : _≡_ {A = Slot (x ∷ y ∷ z ∷ xs)} here (there (there here)) → Void
  diff₂ ()
  diff₃ : _≡_ {A = Slot (x ∷ y ∷ z ∷ xs)} (there here) (there (there here)) → Void
  diff₃ ()

-- The live bank of any successful marked growth has at least three
-- positions. This is a proof about Grow, not a size test in the rule.
large : ∀ {X : Set} (xs : List X) (m : J.Mark _) → Iso (graph _ (F.liftEq (O.Prepare.same xs)) (O.Prepare.Walk.Output.edge xs) (F.liftSites (O.Prepare.sites xs)) m) R.birthPair → Void
large [] m = three
large (_ ∷ []) m = three
large (_ ∷ _ ∷ _) m = three
module Marked {X : Set} (e r : X → X → Bool) (vs : List X) (a b : X) where
  module T = R.Step e r vs a b
  impossible : ∀ {h} → T.up ≡ to h → Iso h R.birthPair → Void
  impossible p i with P.and (O.finished T.G.O.opened) (P.and T.L.covers (T.L.unique T.L.path))
  ... | false = noGrowth (J.View.V.closed (graph X e r vs (arc a b)) a b) p
  ... | true = large T.G.O.rest T.liftMark (compose (fromTo p) i)

onlySource : ∀ {g h} → R.up g ≡ to h → Iso h R.birthPair → Iso J.single g
onlySource {g@(graph _ e r vs (arc a b))} p i with J.View.valid g
... | false = dead p
... | true = absurd (Marked.impossible e r vs a b p i)
onlySource {graph _ _ _ [] bare} p i = absurd (badKind (Iso.markKind (compose (fromTo p) i)))
onlySource {g@(graph _ _ _ (_ ∷ _ ∷ _) bare)} p i with J.View.valid g
... | false = dead p
... | true = dead p
onlySource {graph _ e r (x ∷ []) bare} p i with e x x | r x x in hr
... | false | _ = dead p
... | true | true = dead p
... | true | false = singleIso e r x hr

secondBirth : Proposal J.single R.birthPair
secondBirth = record { built = R.birthPair ; cut = _ ; grown = refl ; recovered = refl
                     ; sameOutput = identity _ ; sameInput = reverseIso (singleIso _ _ _ refl) }
secondProposalLink : Journey.Link J.single R.birthPair
secondProposalLink = record { candidate = secondBirth
  ; image = λ i q → compose (singleUp i (Proposal.grown q)) (Proposal.sameOutput q)
  ; source = λ i q → onlySource (Proposal.grown q) (compose (Proposal.sameOutput q) (reverseIso i)) }

birthPrefix : Journey.Path 2 J.origin R.birthPair
birthPrefix = Journey.step J.single firstProposalLink (Journey.step R.birthPair secondProposalLink Journey.stay)

-- The other three legs need not reuse the certificates in birthPrefix.
twoBirthTrips : ∀ {b c d} → Journey.Path 2 b R.birthPair → Journey.Path 2 b c → Journey.Path 2 d c → Iso J.origin d
twoBirthTrips = Journey.twice {2} birthPrefix
