{-# OPTIONS --cubical --safe #-}
module IsolatedGraphMove where

open import Agda.Builtin.Equality
open import Agda.Builtin.Nat using (Nat; zero; suc)
open import Agda.Builtin.List
open import Agda.Builtin.Bool
open import Agda.Primitive
import BlindMarkedJourney as J
import RetainedEdgeJourney as R

-- C is the union of the permitted local constructions, not a log of a
-- particular run. Quantify over ALL presentations of the same endpoint.
module Core {ℓ k r} {S : Set ℓ} (_≈_ : S → S → Set k)
            (unit : ∀ x → x ≈ x) (C : S → S → Set r) where
  record Link (x y : S) : Set (ℓ ⊔ k ⊔ r) where
    field
      candidate : C x y
      image : ∀ {u v} → x ≈ u → C u v → y ≈ v
      source : ∀ {u v} → y ≈ v → C u v → x ≈ u
  open Link

  -- If two local rules can lead to inequivalent results, neither can
  -- certify the link. No priority order resolves an ambiguous rule.
  forwardUnique : ∀ {x y u v} → Link x y → Link u v → x ≈ u → y ≈ v
  forwardUnique p q e = image p e (candidate q)
  reverseUnique : ∀ {x y u v} → Link x y → Link u v → y ≈ v → x ≈ u
  reverseUnique p q e = source p e (candidate q)

  -- Evidence about independent legs. The reverse leg need not be made
  -- by reversing an outward proof. No proof is an input to a graph rule.
  record Cons (P : S → S → Set (ℓ ⊔ k ⊔ r)) (x z : S) : Set (ℓ ⊔ k ⊔ r) where
    constructor step
    field mid : S
          head : Link x mid
          tail : P mid z
  data Stay (x : S) : S → Set (ℓ ⊔ k ⊔ r) where
    stay : Stay x x
  Path : Nat → S → S → Set (ℓ ⊔ k ⊔ r)
  Path zero = Stay
  Path (suc n) = Cons (Path n)
  sameEnd : ∀ {n x y u v} → Path n x y → Path n u v → x ≈ u → y ≈ v
  sameEnd {zero} stay stay e = e
  sameEnd {suc n} (step _ p ps) (step _ q qs) e = sameEnd {n} ps qs (forwardUnique p q e)
  sameStart : ∀ {n x y u v} → Path n x y → Path n u v → y ≈ v → x ≈ u
  sameStart {zero} stay stay e = e
  sameStart {suc n} (step _ p ps) (step _ q qs) e = reverseUnique p q (sameStart {n} ps qs e)
  twice : ∀ {n x a b c d} → Path n x a → Path n b a → Path n b c → Path n d c → x ≈ d
  twice {n} {b = b} out₁ back₁ out₂ back₂ =
    sameStart {n} out₁ back₂ (sameEnd {n} back₁ out₂ (unit b))

-- Index the LIVE enumeration, not the raw graph carrier. A restriction
-- can retain the old carrier without retaining any of its dead sites.
open import LiveGraphIso public using (Slot; here; there; name; Pos; sign; Flag; flag; kind; Iso)
open Flag public
identity : ∀ g → Iso g g
identity g = record { f = λ i → i ; inv = λ i → i ; left = λ _ → refl ; right = λ _ → refl ; markKind = refl ; marks = λ _ → refl ; edges = λ _ _ → refl }

-- Actual computed proposals, with no stored predecessor. Both readers
-- must agree up to a full marked isomorphism, not just on vertex count.
record Proposal (g h : J.Graph) : Set₁ where
  field
    built cut : J.Graph
    grown : R.up g ≡ J.to built
    recovered : R.down h ≡ J.to cut
    sameOutput : Iso built h
    sameInput : Iso cut g
module Journey = Core Iso identity Proposal

reverseIso : ∀ {g h} → Iso g h → Iso h g
reverseIso p = record { f = inv ; inv = f ; left = right ; right = left
  ; markKind = sym markKind ; marks = m ; edges = e } where
  open Iso p
  sym : ∀ {A : Set} {x y : A} → x ≡ y → y ≡ x
  sym refl = refl
  m : ∀ j → _
  m j with marks (inv j)
  ... | a rewrite right j = sym a
  e : ∀ i j → _
  e i j with edges (inv i) (inv j)
  ... | a rewrite right i | right j = sym a

compose : ∀ {g h k} → Iso g h → Iso h k → Iso g k
compose p q = record { f = λ i → Q.f (P.f i) ; inv = λ j → P.inv (Q.inv j)
  ; left = l ; right = r ; markKind = R.join P.markKind Q.markKind
  ; marks = λ i → R.join (P.marks i) (Q.marks (P.f i))
  ; edges = λ i j → R.join (P.edges i j) (Q.edges (P.f i) (P.f j)) } where
  module P = Iso p
  module Q = Iso q
  l : ∀ i → _
  l i = R.join (R.ap P.inv (Q.left (P.f i))) (P.left i)
  r : ∀ j → _
  r j = R.join (R.ap Q.f (P.right (Q.inv j))) (Q.right j)

-- Sufficient local obligation: successful computations on isomorphic
-- inputs agree. No uniqueness axiom about entire journeys is needed.
Stable : (J.Graph → J.Move) → Set₁
Stable f = ∀ {g h a b} → Iso g h → f g ≡ J.to a → f h ≡ J.to b → Iso a b
certify : Stable R.up → Stable R.down → ∀ {g h} → Proposal g h → Journey.Link g h
certify up down p = record { candidate = p
  ; image = λ e q → compose (reverseIso (sameOutput p)) (compose (up e (grown p) (grown q)) (sameOutput q))
  ; source = λ e q → compose (reverseIso (sameInput p)) (compose (down e (recovered p) (recovered q)) (sameInput q)) } where
  open Proposal

-- Transport a witness across an equality of computed outputs.
fromTo : ∀ {g h} → J.to g ≡ J.to h → Iso g h
fromTo p = cast (R.ap extract p) where
  extract : J.Move → J.Graph
  extract (J.to h) = h
  extract _ = J.origin
  cast : ∀ {g h} → g ≡ h → Iso g h
  cast refl = identity _
data Void : Set where
absurd : ∀ {ℓ} {A : Set ℓ} → Void → A
absurd ()
noSlot : ∀ {A : Set} → Slot {A} [] → Void
noSlot ()
badKind : false ≡ true → Void
badKind ()
emptyUp : ∀ {g h} → Iso J.origin g → R.up g ≡ J.to h → Iso J.single h
emptyUp {J.graph _ _ _ [] J.bare} _ p = fromTo p
emptyUp {J.graph _ _ _ [] (J.arc _ _)} i _ = absurd (badKind (Iso.markKind i))
emptyUp {J.graph _ _ _ (_ ∷ _) _} i _ = absurd (noSlot (Iso.inv i here))

-- A singleton cannot cover two different live positions.
only : ∀ (i : Pos J.single) → i ≡ here
only here = refl
only (there ())
unthere : ∀ {A : Set} {a b : A} {xs} → _≡_ {A = Slot (a ∷ b ∷ xs)} here (there here) → Void
unthere ()
collide : ∀ {g} (i : Iso J.single g) (x y : Pos g) → x ≡ y
collide i x y = R.join (rev (Iso.right i x)) (R.join (R.ap (Iso.f i) (R.join (only (Iso.inv i x)) (rev (only (Iso.inv i y))))) (Iso.right i y)) where
  rev : ∀ {A : Set} {a b : A} → a ≡ b → b ≡ a
  rev refl = refl
singleDown : ∀ {g h} → Iso J.single g → R.down g ≡ J.to h → Iso J.origin h
singleDown {J.graph _ _ _ [] _} i _ = absurd (noSlot (Iso.f i here))
singleDown {J.graph _ _ _ (_ ∷ _ ∷ _) _} i _ = absurd (unthere (collide i here (there here)))
singleDown {J.graph _ _ _ (_ ∷ []) (J.arc _ _)} i _ = absurd (badKind (Iso.markKind i))
singleDown {g@(J.graph _ e r (x ∷ []) J.bare)} i p with J.View.valid g
... | false = impossible p where
  impossible : ∀ {h} → J.invalid ≡ J.to h → Iso J.origin h
  impossible ()
... | true with J.match g J.single
...   | true = fromTo p
...   | false = impossible p where
  impossible : ∀ {h} → J.invalid ≡ J.to h → Iso J.origin h
  impossible ()

firstBirth : Proposal J.origin J.single
firstBirth = record { built = J.single ; cut = J.origin ; grown = refl ; recovered = refl
                    ; sameOutput = identity _ ; sameInput = identity _ }

firstProposalLink : Journey.Link J.origin J.single
firstProposalLink = record { candidate = firstBirth
  ; image = λ i q → compose (emptyUp i (Proposal.grown q)) (Proposal.sameOutput q)
  ; source = λ i q → compose (singleDown i (Proposal.recovered q)) (Proposal.sameInput q) }
