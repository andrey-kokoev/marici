{-# OPTIONS --cubical --safe #-}
module PairCutApplicability where

open import Agda.Builtin.Equality
open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import IsolatedGraphMove
import BlindMarkedJourney as J
import RetainedEdgeJourney as R
import PairPentagonLink as L
import SecondBirthLink as B
import RawPentagonInverse as U
import FlagAlignmentComplete as F
import TipBankContinuation as T
import PairGrowthApplicability as P
import OpenedBoundaryBank as O
import PairForwardSeed as S
import SewnCornerSpoke as N
import IncidenceChoiceInvariant as C
open F using (_∙_; sym)

unique : F.Unique R.birthPair
unique here here _ = refl
unique here (there here) ()
unique (there here) here ()
unique (there here) (there here) _ = refl

record Cut (g : J.Graph) : Set₁ where
  field source : J.Graph
        cut : R.down g ≡ J.to source
        single : Iso J.single source
        restored : U.Restores g (R.up source)

module Read {X : Set} (e r : X → X → Bool) (vs : List X) (a b : X) where
  module Q = P.Pair e r vs a b
  open Q.D using (g; module V)
  module A = U.Select (e a)
  module Z = U.Select (e b)
  module Step = R.Step e r vs a b
  module Good (valid : J.View.valid g ≡ true) (iso : Iso R.birthPair g) where
    module G = Q.Good valid iso
    module Src = Q.Src
    simple = L.lAnd V.simple valid
    sel : ∀ x y → T.filter (e a) vs ≡ x ∷ [] → T.filter (e b) vs ≡ y ∷ [] → Cut g
    sel x y ax by = record { source = h ; cut = accepted ; single = B.singleIso e r x loop ; restored = U.reverseUndo g h accepted } where
      module I = A.One (A.pick vs x ax)
      module K = Z.One (Z.pick vs y by)
      ex : e x x ≡ true
      ex = sym (R.ap (λ z → e z z) I.value) ∙ L.lAnd (e (name I.pos) (name I.pos)) (Src.rowOK simple I.pos)
      loop : r x x ≡ false
      loop = sym (R.ap (λ z → r z z) I.value) ∙ Src.simpleAt simple I.pos
      tipLoop : r y y ≡ false
      tipLoop = sym (R.ap (λ z → r z z) K.value) ∙ Src.simpleAt simple K.pos
      noLink : ∀ i → N.not (S.and (N.not (e x (name i))) (r y (name i))) ≡ true
      noLink i with e a (name i) in hit | G.cover i
      ... | true | _ rewrite I.unique i hit | I.value | ex = refl
      ... | false | t rewrite K.unique i t | K.value | tipLoop with e x y
      ...   | true = refl
      ...   | false = refl
      raw : Step.read ≡ O.done (x ∷ [])
      raw rewrite ax | by | P.every vs (λ z → N.not (S.and (N.not (e x z)) (r y z))) noLink = refl
      h = J.graph X e r (x ∷ []) J.bare
      module New = J.Birth e x
      grows : R.up h ≡ J.to New.start
      grows rewrite ex | loop = refl
      maps = compose (reverseIso iso) (B.birthIso e x ex)
      matches = F.Align.matches maps (F.carry (reverseIso iso) unique)
      cutRead : R.rawDown g ≡ J.to h
      cutRead rewrite raw = refl
      accepted : R.down g ≡ J.to h
      accepted rewrite valid | cutRead | grows | matches = refl
    cut : Cut g
    cut with T.filter (e a) vs in ax | T.filter (e b) vs in by | G.ra | G.rb
    ... | x ∷ [] | y ∷ [] | _ | _ = sel x y ax by
    ... | [] | _ | () | _
    ... | _ ∷ _ ∷ _ | _ | () | _
    ... | _ ∷ [] | [] | _ | ()
    ... | _ ∷ [] | _ ∷ _ ∷ _ | _ | ()

cut : ∀ g → J.View.valid g ≡ true → Iso R.birthPair g → Cut g
cut (J.graph _ _ _ _ J.bare) _ iso = absurd (C.no (sym (Iso.markKind iso)))
cut (J.graph _ e r xs (J.arc a b)) = Read.Good.cut e r xs a b
