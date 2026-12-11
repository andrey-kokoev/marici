{-# OPTIONS --cubical --safe #-}
module PentagonCutApplicability where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Equality
open import Agda.Builtin.Maybe
open import IsolatedGraphMove
import BlindMarkedJourney as J
import RetainedEdgeJourney as R
import RawPentagonInverse as U
import PairGrowthApplicability as P
import PairPentagonLink as L
import PairForwardSeed as S
import SewnCornerSpoke as N
import IncidenceChoiceInvariant as C
import TipBankContinuation as T
import OpenedBoundaryBank as O
import FlagAlignment as A
import FlagAlignmentComplete as F
import PentagonReaderFacts as Facts
open F using (_∙_; sym)

record Cut (g : J.Graph) : Set₁ where
  field source : J.Graph
        cut : R.down g ≡ J.to source
        pair : Iso R.birthPair source
        restored : U.Restores g (R.up source)

pent = R.birthPent
color = A.color pent
lookup = A.seek (J.Graph.sites pent) color
found : ∀ i → lookup (color i) ≡ just i
found = L.five _ refl refl refl refl refl
unique : ∀ i j → color i ≡ color j → i ≡ j
unique i j h = inj (sym (found i) ∙ R.ap lookup h ∙ found j) where
  inj : ∀ {i j : Pos pent} → just i ≡ just j → i ≡ j
  inj refl = refl
first last : Flag → Bool
first (arc a b) = a
first bare = false
last (arc a b) = b
last bare = false
root tip : Pos pent
root = there (there (there here))
tip = there (there (there (there here)))
rootOnly : ∀ i → first (flag pent i) ≡ true → i ≡ root
rootOnly = L.five _ (λ ()) (λ ()) (λ ()) (λ _ → refl) (λ ())
tipOnly : ∀ i → last (flag pent i) ≡ true → i ≡ tip
tipOnly = L.five _ (λ ()) (λ ()) (λ ()) (λ ()) (λ _ → refl)

module Read {X : Set} (e r : X → X → Bool) (vs : List X) (a b : X) where
  module Q = Facts.Scan e r vs a b
  open Q.Src.D using (g; module V)
  module Good (ok : J.View.valid g ≡ true) (iso : Iso g pent) where
    module G = Q.Good ok iso
    open Iso iso
    ra = L.lAnd (V.represented a) G.live
    sel : ∀ x y → T.filter (e a) vs ≡ x ∷ [] → T.filter (e b) vs ≡ y ∷ [] → Cut g
    sel x y ax by = record { source = h ; cut = accepted ; pair = pair ; restored = U.reverseUndo g h accepted } where
      module D = G.Endpoints x y ax by
      module I = D.Root
      module K = D.Tip
      h = J.graph X e r (x ∷ y ∷ []) (J.arc x y)
      ri = rootOnly (f I.pos) (sym (R.ap first (marks I.pos)) ∙ I.hit)
      ti = tipOnly (f K.pos) (sym (R.ap last (marks K.pos)) ∙ K.hit)
      rootRow : ∀ i → r a (name {xs = vs} i) ≡ r x (name i)
      rootRow i = L.iffEq _ _ (L.lAnd (S.iff (r a z) (r x z)) (L.rAnd (S.iff (e a z) (e z a)) (L.at pred i (get x ax ra)))) where
        z = name i
        pred = λ w → S.and (S.iff (e a w) (e w a)) (S.and (S.iff (r a w) (r x w)) (S.iff (r w a) (r w x)))
        get : ∀ u → T.filter (e a) vs ≡ u ∷ [] → V.represented a ≡ true → O.every vs (λ w → S.and (S.iff (e a w) (e w a)) (S.and (S.iff (r a w) (r u w)) (S.iff (r w a) (r w u)))) ≡ true
        get u q h rewrite q = h
      colorEq : ∀ i → A.color g i ≡ color (f i)
      colorEq i = eq3 (marks i) leftR rightR where
        leftR = rootRow i ∙ sym (R.ap (λ u → r u (name i)) I.value) ∙ edges I.pos i ∙ R.ap (λ k → sign pent k (f i)) ri
        rightR = G.row y by i ∙ sym (R.ap (λ u → r u (name i)) K.value) ∙ edges K.pos i ∙ R.ap (λ k → sign pent k (f i)) ti
        eq3 : ∀ {a b c d u v} → a ≡ b → c ≡ d → u ≡ v → A.refine a c u ≡ A.refine b d v
        eq3 refl refl refl = refl
      Out = R.Output.result ([] {A = X})
      model = L.basePent {X}
      same : ∀ i → color i ≡ A.color Out (Iso.f model i)
      same = L.five _ refl refl refl refl refl
      matches = F.colorMatch g Out (F.By.aligned (compose iso model) (A.color g) (A.color Out) (λ i → colorEq i ∙ same (f i)) distinguish) where
        distinguish : ∀ i j → A.color g i ≡ A.color g j → i ≡ j
        distinguish i j q = sym (left i) ∙ R.ap inv (unique _ _ (sym (colorEq i) ∙ q ∙ colorEq j)) ∙ left j
      neq : root ≡ tip → Void
      neq ()
      xy : e x y ≡ false
      xy with e x y in t
      ... | false = refl
      ... | true = absurd (neq (sym ri ∙ R.ap f (D.liveEq I.pos K.pos (R.ap (λ u → e u (name K.pos)) I.value ∙ R.ap (e x) K.value ∙ t)) ∙ ti))
      yx = sym (R.ap (e y) I.value) ∙ sym (R.ap (λ u → e u (name I.pos)) K.value) ∙ D.eqSym K.pos I.pos ∙ R.ap (λ u → e u (name K.pos)) I.value ∙ R.ap (e x) K.value ∙ xy
      table : ∀ i j → r (name i) (name j) ≡ sign pent (f i) (f j)
      table = edges
      link = sym (R.ap (r x) K.value) ∙ sym (R.ap (λ u → r u (name K.pos)) I.value) ∙ table I.pos K.pos ∙ R.ap (λ k → sign pent k (f K.pos)) ri ∙ R.ap (sign pent root) ti
      back = sym (R.ap (r y) I.value) ∙ sym (R.ap (λ u → r u (name I.pos)) K.value) ∙ table K.pos I.pos ∙ R.ap (λ k → sign pent k (f I.pos)) ti ∙ R.ap (sign pent tip) ri
      lx = sym (R.ap (λ u → r u u) I.value) ∙ Q.Src.simpleAt D.simple I.pos
      ly = sym (R.ap (λ u → r u u) K.value) ∙ Q.Src.simpleAt D.simple K.pos
      simple : J.View.V.simple h ≡ true
      simple rewrite xy | yx | D.xx | D.yy | lx | ly | link | back = refl
      pair = L.pairTable e r x y simple link
      repX : J.View.V.represented h x ≡ true
      repX rewrite D.xx | xy | D.xx | xy | yx | lx | link | back = refl
      repY : J.View.V.represented h y ≡ true
      repY rewrite yx | D.yy | yx | D.yy | xy | ly | link | back = refl
      resolved : J.View.V.resolved h x y ≡ true
      resolved rewrite D.xx | xy | yx | D.yy | xy | link = refl
      valid : J.View.valid h ≡ true
      valid rewrite simple | repX | repY | xy | link | resolved = refl
      grows = P.Pair.Good.grows e r (x ∷ y ∷ []) x y valid pair
      accepted : R.down g ≡ J.to h
      accepted rewrite ok | D.raw | grows | matches = refl
    cut : Cut g
    cut with T.filter (e a) vs in ax | T.filter (e b) vs in by | ra | G.rb
    ... | x ∷ [] | y ∷ [] | _ | _ = sel x y ax by
    ... | [] | _ | () | _
    ... | _ ∷ _ ∷ _ | _ | () | _
    ... | _ ∷ [] | [] | _ | ()
    ... | _ ∷ [] | _ ∷ _ ∷ _ | _ | ()
cut : ∀ g → J.View.valid g ≡ true → Iso R.birthPent g → Cut g
cut (J.graph _ _ _ _ J.bare) _ iso = absurd (C.no (sym (Iso.markKind iso)))
cut (J.graph _ e r xs (J.arc a b)) ok iso = Read.Good.cut e r xs a b ok (reverseIso iso)
