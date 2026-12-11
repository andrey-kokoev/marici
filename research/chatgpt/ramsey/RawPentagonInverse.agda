{-# OPTIONS --cubical --safe #-}
module RawPentagonInverse where

open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import Agda.Builtin.Bool
open import IsolatedGraphMove
import BlindMarkedJourney as J
import RetainedEdgeJourney as R
import PairPentagonLink as L
import IncidenceChoiceInvariant as C
import TipBankContinuation as T
import OpenedBoundaryBank as O
import PairForwardSeed as P
import SewnCornerSpoke as S
import SecondBirthLink as B
import LiveSlotCapacity as K
open import PairSeedReplay using (old)
open R using (ap; join)
open C using (sym)

module Select {X : Set} (p : X → Bool) where
  record One (xs : List X) (x : X) : Set where
    field pos : Slot xs
          value : name pos ≡ x
          hit : p (name pos) ≡ true
          unique : ∀ i → p (name i) ≡ true → i ≡ pos
  none : ∀ xs → T.filter p xs ≡ [] → ∀ i → p (name {xs = xs} i) ≡ true → Void
  none [] _ ()
  none (x ∷ xs) h i t with p x in px
  ... | true = clash h where
    clash : ∀ {y : X} {ys} → y ∷ ys ≡ [] → Void
    clash ()
  ... | false = go i t where
    go : ∀ i → p (name {xs = x ∷ xs} i) ≡ true → Void
    go here s = C.no (join (sym px) s)
    go (there j) s = none xs h j s
  pick : ∀ xs x → T.filter p xs ≡ (x ∷ []) → One xs x
  pick [] _ ()
  pick (a ∷ xs) x h with p a in pa
  ... | true = record { pos = here ; value = hd h ; hit = pa ; unique = uniq } where
    hd : ∀ {y z : X} {ys zs} → y ∷ ys ≡ z ∷ zs → y ≡ z
    hd refl = refl
    tl : ∀ {y z : X} {ys zs} → y ∷ ys ≡ z ∷ zs → ys ≡ zs
    tl refl = refl
    uniq : ∀ i → p (name {xs = a ∷ xs} i) ≡ true → i ≡ here
    uniq here _ = refl
    uniq (there j) t = absurd (none xs (tl h) j t)
  ... | false = record { pos = there pos ; value = value ; hit = hit ; unique = uniq } where
    open One (pick xs x h)
    uniq : ∀ i → p (name {xs = a ∷ xs} i) ≡ true → i ≡ there pos
    uniq here s = absurd (C.no (join (sym pa) s))
    uniq (there j) s = ap there (unique j s)

module Source {X : Set} (e r : X → X → Bool) (vs : List X) (a b : X) where
  module D = L.Live e r vs a b
  open D using (g; module V)
  module A = Select (e a)
  module B′ = Select (e b)
  symRow : X → X → Bool
  symRow x y = P.and (P.iff (e x y) (e y x)) (P.iff (r x y) (r y x))
  row : X → Bool
  row x = P.and (e x x) (P.and (S.not (r x x)) (O.every vs (symRow x)))
  rowOK : V.simple ≡ true → ∀ i → row (name {xs = vs} i) ≡ true
  rowOK h i = L.at row i (L.rAnd (V.distinct vs) h)
  simpleAt : V.simple ≡ true → ∀ (i : Slot vs) → r (name i) (name i) ≡ false
  simpleAt h i = L.neg _ (L.lAnd (S.not (r x x)) {O.every vs (symRow x)} (L.rAnd (e x x) (rowOK h i))) where x = name i
  symmetric : V.simple ≡ true → ∀ (i j : Slot vs) → r (name i) (name j) ≡ r (name j) (name i)
  symmetric h i j = L.iffEq _ _ (L.rAnd (P.iff (e x y) (e y x)) (L.at (symRow x) j (L.rAnd (S.not (r x x)) (L.rAnd (e x x) (rowOK h i))))) where
    x = name i
    y = name j
  pair : V.simple ≡ true → V.resolved a b ≡ true → L.Covered g → Iso R.birthPair g
  pair simple ok cover with T.filter (e a) vs in aa | T.filter (e b) vs in bb
  ... | x ∷ [] | y ∷ [] = record { f = f ; inv = inv ; left = left ; right = right ; markKind = refl ; marks = marks ; edges = edges } where
    module A′ = A.One (A.pick vs x aa)
    module B″ = B′.One (B′.pick vs y bb)
    i = A′.pos
    j = B″.pos
    red : r (name i) (name j) ≡ true
    red rewrite A′.value | B″.value = L.rAnd (S.not (e x y)) ok
    diff : i ≡ j → Void
    diff h = C.no (join (sym (simpleAt simple j)) (join (ap (λ k → r (name k) (name j)) (sym h)) red))
    ai : e a (name j) ≡ false
    ai with e a (name j) in h
    ... | false = refl
    ... | true = absurd (diff (sym (A′.unique j h)))
    bj : e b (name i) ≡ false
    bj with e b (name i) in h
    ... | false = refl
    ... | true = absurd (diff (B″.unique i h))
    f : Pos R.birthPair → Pos g
    f here = i
    f (there here) = j
    inv : Pos g → Pos R.birthPair
    inv k with e a (name k)
    ... | true = here
    ... | false = there here
    left : ∀ k → inv (f k) ≡ k
    left here rewrite A′.hit = refl
    left (there here) rewrite ai = refl
    right : ∀ k → f (inv k) ≡ k
    right k with e a (name k) in h | cover k
    ... | true | _ = sym (A′.unique k h)
    ... | false | t = sym (B″.unique k t)
    marks : ∀ k → flag R.birthPair k ≡ flag g (f k)
    marks here rewrite A′.hit | bj = refl
    marks (there here) rewrite ai | B″.hit = refl
    edges : ∀ k l → sign R.birthPair k l ≡ sign g (f k) (f l)
    edges here here = sym (simpleAt simple i)
    edges here (there here) = sym red
    edges (there here) here = join (sym red) (symmetric simple i j)
    edges (there here) (there here) = sym (simpleAt simple j)
  ... | [] | _ = absurd (C.no ok)
  ... | _ ∷ _ ∷ _ | _ = absurd (C.no ok)
  ... | _ ∷ [] | [] = absurd (C.no ok)
  ... | _ ∷ [] | _ ∷ _ ∷ _ = absurd (C.no ok)

Restores : J.Graph → J.Move → Set
Restores g (J.to h) = Iso h g
Restores _ _ = Void

-- Any successful reverse step regrows to an isomorphic graph. This is
-- about the public computations, with no Proposal or matching premise.
validated : ∀ g m h → R.validate g m ≡ J.to h → Restores g (R.up h)
validated g J.stop h p = B.stopped p
validated g J.invalid h p = B.dead p
validated g (J.to x) h p with R.up x in ux
... | J.invalid = B.dead p
... | J.stop = B.dead p
... | J.to y with J.match g y in ok
...   | false = B.dead p
...   | true = transport p where
  proof : Restores g (R.up x)
  proof rewrite ux = reverseIso (J.matchSound g y ok)
  transport : ∀ {h} → J.to x ≡ J.to h → Restores g (R.up h)
  transport refl = proof
reverseUndo : ∀ g h → R.down g ≡ J.to h → Restores g (R.up h)
reverseUndo g h p with J.View.valid g
... | false = B.dead p
... | true = validated g (R.rawDown g) h p

module Forward {X : Set} (e r : X → X → Bool) (vs : List X) (a b : X) where
  module D = L.Live e r vs a b
  open D using (g; module V; module W)
  raw : J.View.valid g ≡ true → ∀ h → D.D.up ≡ J.to h → Iso h R.birthPent → Restores g (R.down h)
  raw valid h p iso with D.guard in ok
  ... | false = B.noGrowth (V.closed a b) p
  ... | true = finish W.rest (K.emptyRest W.rest (compose (fromTo p) iso)) p where
    pair = Source.pair e r vs a b (L.lAnd V.simple valid)
      (L.rAnd (r a b) (L.rAnd (S.not (e a b)) (L.rAnd (V.represented b) (L.rAnd (V.represented a) (L.rAnd V.simple valid)))))
      (D.pentCovers valid (recover ok p) iso) where
        recover : D.guard ≡ true → J.to (R.Output.result W.rest) ≡ J.to h → D.D.up ≡ J.to h
        recover ok eq rewrite ok = eq
    finish : ∀ {h′} (xs : List X) → xs ≡ [] → J.to (R.Output.result xs) ≡ J.to h′ → Restores g (R.down h′)
    finish .[] refl refl = compose (reverseIso (L.pairTable (J.Graph.eq Out.result) (J.Graph.edge Out.result) (old Out.c) (old Out.s) refl refl)) pair where
      module Out = R.Output ([] {A = X})
forwardUndo : ∀ g h → R.up g ≡ J.to h → Iso h R.birthPent → Restores g (R.down h)
forwardUndo g@(J.graph _ _ _ _ J.bare) h p iso = absurd (C.no (L.Base.marked (L.baseSource {g = g} p iso)))
forwardUndo g@(J.graph _ e r vs (J.arc a b)) h p iso with J.View.valid g in ok
... | false = B.dead p
... | true = Forward.raw e r vs a b ok h p iso
