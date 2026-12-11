{-# OPTIONS --cubical --safe #-}
module PairPentagonLink where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import IsolatedGraphMove
import BlindMarkedJourney as J
import RetainedEdgeJourney as R
import SecondBirthLink as B
import IncidenceChoiceInvariant as C
import OpenedBoundaryBank as O
import TipBankContinuation as T
import MarkedGraphReadback as M
import PairForwardSeed as P
import SewnCornerSpoke as S
import LiveSlotCapacity as K
open J using (Graph; graph; to)
open R using (join; ap)
open C using (sym)

lAnd : ∀ a {b} → P.and a b ≡ true → a ≡ true
lAnd true _ = refl
lAnd false ()
rAnd : ∀ a {b} → P.and a b ≡ true → b ≡ true
rAnd true h = h
rAnd false ()
iffEq : ∀ a b → P.iff a b ≡ true → a ≡ b
iffEq true true _ = refl
iffEq false false _ = refl
iffEq true false ()
iffEq false true ()
neg : ∀ a → S.not a ≡ true → a ≡ false
neg false _ = refl
neg true ()
at : ∀ {X : Set} {xs : List X} (p : X → Bool) (i : Slot xs) → O.every xs p ≡ true → p (name i) ≡ true
at p here = lAnd _
at p (there i) h = at p i (rAnd _ h)

Marked : Graph → Set
Marked g = kind g ≡ true
coveredFlag : Flag → Bool
coveredFlag (arc a b) = P.or a b
coveredFlag bare = false
Covered : Graph → Set
Covered g = ∀ i → coveredFlag (flag g i) ≡ true
carry : ∀ {g h} → Iso g h → Covered h → Covered g
carry e c i = join (ap coveredFlag (Iso.marks e i)) (c (Iso.f e i))
pairCovered : Covered R.birthPair
pairCovered here = refl
pairCovered (there here) = refl

-- One eliminator per live position, for the finite output table only.
five : ∀ {X : Set} {a b c d e : X} (P : Slot (a ∷ b ∷ c ∷ d ∷ e ∷ []) → Set) → P here → P (there here) → P (there (there here)) → P (there (there (there here))) → P (there (there (there (there here)))) → ∀ i → P i
five _ a _ _ _ _ here = a
five _ _ b _ _ _ (there here) = b
five _ _ _ c _ _ (there (there here)) = c
five _ _ _ _ d _ (there (there (there here))) = d
five _ _ _ _ _ e (there (there (there (there here)))) = e
copy₅ : ∀ {X Y : Set} {a b c d e : X} {u v w x y : Y} → Slot (a ∷ b ∷ c ∷ d ∷ e ∷ []) → Slot (u ∷ v ∷ w ∷ x ∷ y ∷ [])
copy₅ = five _ here (there here) (there (there here)) (there (there (there here))) (there (there (there (there here))))
basePent : ∀ {X : Set} → Iso R.birthPent (R.Output.result ([] {A = X}))
basePent = record { f = copy₅ ; inv = copy₅ ; left = five _ refl refl refl refl refl ; right = five _ refl refl refl refl refl
  ; markKind = refl ; marks = five _ refl refl refl refl refl ; edges = five _ (five _ refl refl refl refl refl) (five _ refl refl refl refl refl) (five _ refl refl refl refl refl) (five _ refl refl refl refl refl) (five _ refl refl refl refl refl) }

module Live {X : Set} (e r : X → X → Bool) (vs : List X) (a b : X) where
  g = graph X e r vs (J.arc a b)
  module V = M.Reader e r vs
  module D = R.Step e r vs a b
  module L = D.L
  module W = D.G.O
  pred : X → Bool
  pred z = P.and (S.not (P.or (e z a) (e z a))) (r b z)
  module Scan = C.Scan e r vs a b pred
  repSym : ∀ x (i : Slot vs) → V.represented x ≡ true → e x (name i) ≡ e (name i) x
  repSym x i h with T.filter (e x) vs
  ... | [] = absurd (C.no h)
  ... | _ ∷ _ ∷ _ = absurd (C.no h)
  ... | y ∷ [] = iffEq _ _ (lAnd _ (at (λ z → P.and (P.iff (e x z) (e z x)) (P.and (P.iff (r x z) (r y z)) (P.iff (r z x) (r z y)))) i h))
  tipHit : Covered g → V.represented a ≡ true → ∀ {z} → Scan.Spec vs (W.one z) → e b z ≡ true
  tipHit cov rep (Scan.one i hit _) with e (name i) a in h
  ... | true = absurd (C.no hit)
  ... | false = get (e a (name i)) (join (repSym a i rep) h) (cov i) where
    get : ∀ u {v} → u ≡ false → P.or u v ≡ true → v ≡ true
    get false refl t = t
  noRepeat : ∀ z zs → e b z ≡ true → L.unique (b ∷ z ∷ zs) ≡ true → Void
  noRepeat z zs eq h rewrite eq = C.no h
  noTail : Covered g → V.represented a ≡ true → ∀ fuel → L.unique (b ∷ O.layoutIndex (W.tailPath fuel a b)) ≡ true → O.layoutIndex (W.tailPath fuel a b) ≡ []
  noTail cov rep [] u = refl
  noTail cov rep (_ ∷ fuel) u with W.choose pred vs | Scan.scan vs
  ... | W.none | _ = refl
  ... | W.many | _ = refl
  ... | W.one z | s with W.tailPath fuel b z
  ...   | O.branch = refl
  ...   | O.exhausted = refl
  ...   | O.done zs = absurd (noRepeat z zs (tipHit cov rep s) u)
  guard = P.and (O.finished W.opened) (P.and L.covers (L.unique L.path))
  pairImage : Covered g → J.View.valid g ≡ true → ∀ {h} → D.up ≡ to h → Iso R.birthPent h
  pairImage cov valid p with guard in ok
  ... | false = B.noGrowth (V.closed a b) p
  ... | true = compose basePent (compose (reverseIso (fromTo (ap (λ xs → to (R.Output.result xs)) restEq))) (fromTo p)) where
    restEq = noTail cov (lAnd _ (rAnd V.simple valid)) vs (rAnd L.covers (rAnd (O.finished W.opened) ok))
  pentCovers : J.View.valid g ≡ true → ∀ {h} → D.up ≡ to h → Iso h R.birthPent → Covered g
  pentCovers valid p i with guard in ok
  ... | false = B.noGrowth (V.closed a b) p
  ... | true = allCovered (K.emptyRest W.rest (compose (fromTo p) i)) (lAnd L.covers (rAnd (O.finished W.opened) ok)) where
    allCovered : ∀ {xs} → xs ≡ [] → O.every vs (λ z → P.or (e a z) (L.has z (b ∷ xs))) ≡ true → Covered g
    allCovered refl cover j with e a (name j) | e (name j) b in eb | at (λ z → P.or (e a z) (L.has z (b ∷ []))) j cover
    ... | true | _ | _ = refl
    ... | false | false | ()
    ... | false | true | t = join (repSym b j (lAnd _ (rAnd (V.represented a) (rAnd V.simple valid)))) eb

image : ∀ {g h} → Iso R.birthPair g → R.up g ≡ to h → Iso R.birthPent h
image {graph _ _ _ _ J.bare} i _ = absurd (C.no (sym (Iso.markKind i)))
image {g@(graph _ e r vs (J.arc a b))} i p with J.View.valid g in ok
... | false = B.dead p
... | true = Live.pairImage e r vs a b (carry (reverseIso i) pairCovered) ok p

record Base (g : Graph) : Set where
  constructor base
  field marked : Marked g
        covers : Covered g
pullBase : ∀ {g h} → Iso g h → Base h → Base g
pullBase e b = base (join (Iso.markKind e) (Base.marked b)) (carry e (Base.covers b))
open import DiagonalQuota using (_≤_; s)
small₁ : 5 ≤ 1 → Void
small₁ (s ())
small₂ : 5 ≤ 2 → Void
small₂ (s (s ()))
baseSource : ∀ {g h} → R.up g ≡ to h → Iso h R.birthPent → Base g
baseSource {graph _ _ _ [] J.bare} p i = absurd (small₁ (K.capacity (reverseIso (compose (fromTo p) i))))
baseSource {g@(graph _ e r (x ∷ []) J.bare)} p i with J.View.valid g
... | false = B.dead p
... | true = absurd (small₂ (K.capacity (reverseIso (compose (fromTo p) i))))
baseSource {g@(graph _ _ _ (_ ∷ _ ∷ _) J.bare)} p i with J.View.valid g
... | false = B.dead p
... | true = B.dead p
baseSource {g@(graph _ e r vs (J.arc a b))} p i with J.View.valid g in ok
... | false = B.dead p
... | true = base refl (Live.pentCovers e r vs a b ok p i)

-- A returned cut uses its actual first two live sites as its mark.
-- Validity checks their sign; coverage rules out any third site.
pairTable : ∀ {X} (e r : X → X → Bool) x y → M.Reader.simple e r (x ∷ y ∷ []) ≡ true → r x y ≡ true → Iso R.birthPair (graph X e r (x ∷ y ∷ []) (J.arc x y))
pairTable e r x y v edge with e x y in hxy
... | true = absurd (C.no v)
... | false with e x x in hxx
...   | false = absurd (C.no v)
...   | true with r x x in lxx
...     | true = absurd (C.no v)
...     | false with e y x in hyx
...       | true = absurd (C.no v)
...       | false with r x y in lxy | r y x in lyx
...         | false | true = absurd (C.no v)
...         | true | false = absurd (C.no v)
...         | false | false = absurd (C.no edge)
...         | true | true with e y y in hyy | r y y in lyy
...           | false | _ = absurd (C.no v)
...           | true | true = absurd (C.no v)
...           | true | false = record { f = B.copy₂ ; inv = B.copy₂
    ; left = λ { here → refl ; (there here) → refl } ; right = λ { here → refl ; (there here) → refl }
    ; markKind = refl ; marks = λ { here → m ; (there here) → n }
    ; edges = λ { here here → sym lxx ; here (there here) → sym lxy ; (there here) here → sym lyx ; (there here) (there here) → sym lyy } } where
  m : arc true false ≡ arc (e x x) (e y x)
  m rewrite hxx | hyx = refl
  n : arc false true ≡ arc (e x y) (e y y)
  n rewrite hxy | hyy = refl

-- A proof about the raw reader. Verification can reject the candidate,
-- but cannot change its live sites or mark.
data Unit : Set where unit : Unit
Regular : J.Move → Set
Regular (to g) = J.View.valid g ≡ true → Base g → Iso R.birthPair g
Regular _ = Unit
notNot : ∀ a → S.not (S.not a) ≡ true → a ≡ true
notNot true _ = refl
notNot false ()
module Cut {X : Set} (e r : X → X → Bool) (x y : X) (zs : List X) where
  vs = x ∷ y ∷ zs
  g = graph X e r vs (J.arc x y)
  module V = M.Reader e r vs
  simple : J.View.valid g ≡ true → V.simple ≡ true
  simple = lAnd V.simple
  distinct : J.View.valid g ≡ true → V.distinct vs ≡ true
  distinct v = lAnd (V.distinct vs) (simple v)
  edge : J.View.valid g ≡ true → r x y ≡ true
  edge v = lAnd (r x y) (rAnd (S.not (e x y)) (rAnd (V.represented y) (rAnd (V.represented x) (rAnd V.simple v))))
  miss : ∀ u {us} → V.distinct (u ∷ us) ≡ true → ∀ (i : Slot us) → e u (name i) ≡ false
  miss u {us} d i = neg _ (at (λ z → S.not (e u z)) i (notNot _ (lAnd (S.not (V.member u us)) d)))
cutRegular : ∀ {X} (e r : X → X → Bool) x y zs → Regular (to (Cut.g e r x y zs))
cutRegular e r x y [] v _ = pairTable e r x y (Cut.simple e r x y [] v) (Cut.edge e r x y [] v)
cutRegular e r x y (z ∷ zs) v b = absurd (C.no (join (sym bothMiss) (Base.covers b (there (there here))))) where
  module H = Cut e r x y (z ∷ zs)
  dist = H.distinct v
  dx = H.miss x {y ∷ z ∷ zs} dist (there here)
  dy = H.miss y {z ∷ zs} (rAnd (S.not (H.V.member x (y ∷ z ∷ zs))) dist) here
  bothMiss : P.or (e x z) (e y z) ≡ false
  bothMiss rewrite dx | dy = refl
rawRegular : ∀ {X} (e r : X → X → Bool) vs a b → Regular (R.Step.down e r vs a b)
rawRegular e r vs a b with R.Step.read e r vs a b
... | O.done (x ∷ y ∷ zs) = cutRegular e r x y zs
... | O.done (x ∷ []) = λ _ b → absurd (C.no (Base.marked b))
... | O.done [] = unit
... | O.branch = unit
... | O.exhausted = unit
upValid : ∀ g {h} → R.up g ≡ to h → J.View.valid g ≡ true
upValid g@(graph _ _ _ _ J.bare) p with J.View.valid g
... | false = B.dead p
... | true = refl
upValid g@(graph _ _ _ _ (J.arc _ _)) p with J.View.valid g
... | false = B.dead p
... | true = refl
checked : ∀ g m {h} → Regular m → R.validate g m ≡ to h → Base h → Iso R.birthPair h
checked g J.stop _ p _ = B.stopped p
checked g J.invalid _ p _ = B.dead p
checked g (to k) reg p b with R.up k in upK
... | J.stop = B.dead p
... | J.invalid = B.dead p
... | to rebuilt with J.match g rebuilt
...   | false = B.dead p
...   | true = compose (reg (upValid k upK) (pullBase (fromTo p) b)) (fromTo p)
source : ∀ {u v} → Iso R.birthPent v → Proposal u v → Iso R.birthPair u
source {v = graph _ _ _ _ J.bare} i _ = absurd (C.no (sym (Iso.markKind i)))
source {v = v@(graph _ e r vs (J.arc a b))} i q = finish (Proposal.recovered q) where
  module Q = Proposal q
  uBase = baseSource Q.grown (compose Q.sameOutput (reverseIso i))
  finish : R.down v ≡ to Q.cut → _
  finish p with J.View.valid v
  ... | false = B.dead p
  ... | true = compose (checked v (R.rawDown v) (rawRegular e r vs a b) p (pullBase Q.sameInput uBase)) Q.sameInput

-- These theorems are about Proposal: both computations and both
-- isomorphisms are premises. They are not inverse laws for raw R.up.
-- RawPentagonInverse proves the raw laws separately for the repaired
-- gate. PairPentagonForwardAlias tests rejection of the old counterexample.
checkedProposal : Proposal R.birthPair R.birthPent
checkedProposal = record { built = R.birthPent ; cut = _ ; grown = refl ; recovered = refl ; sameOutput = identity _ ; sameInput = reverseIso (pairTable (J.Graph.eq R.birthPent) (J.Graph.edge R.birthPent) J.Ref.root′ J.Ref.tip′ refl refl) }
checkedProposalLink : Journey.Link R.birthPair R.birthPent
checkedProposalLink = record { candidate = checkedProposal ; image = λ i q → compose (image i (Proposal.grown q)) (Proposal.sameOutput q) ; source = source }

checkedProposalPrefix : Journey.Path 3 J.origin R.birthPent
checkedProposalPrefix = Journey.step J.single firstProposalLink (Journey.step R.birthPair B.secondProposalLink (Journey.step R.birthPent checkedProposalLink Journey.stay))
