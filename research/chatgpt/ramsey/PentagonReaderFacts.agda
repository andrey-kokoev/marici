{-# OPTIONS --cubical --safe #-}
module PentagonReaderFacts where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import IsolatedGraphMove
import BlindMarkedJourney as J
import RetainedEdgeJourney as R
import PairForwardSeed as P
import PairGrowthApplicability as PG
import PairPentagonLink as L
import RawPentagonInverse as U
import TipBankContinuation as T
import OpenedBoundaryBank as O
import SewnCornerSpoke as S
import FlagAlignmentComplete as F
import IncidenceChoiceInvariant as C
open F using (_∙_; sym)

-- All neighbors of a pentagon site form an independent set. Check the
-- finite reference once. Transport the result by the edge bijection.
independent : (p i j : Pos R.birthPent) → sign R.birthPent p i ≡ true → sign R.birthPent p j ≡ true → sign R.birthPent i j ≡ false
independent p i j = use (table p i j) where
  every : ∀ {A : Set} (xs : List A) → (Slot xs → Bool) → Bool
  every [] _ = true
  every (_ ∷ xs) f = P.and (f here) (every xs (λ k → f (there k)))
  at : ∀ {A : Set} {xs : List A} (f : Slot xs → Bool) → every xs f ≡ true → ∀ k → f k ≡ true
  at f h here = L.lAnd _ h
  at f h (there k) = at (λ z → f (there z)) (L.rAnd _ h) k
  xs = J.Graph.sites R.birthPent
  t = sign R.birthPent
  pred : Pos R.birthPent → Pos R.birthPent → Pos R.birthPent → Bool
  pred = λ p i j → S.not (P.and (t p i) (P.and (t p j) (t i j)))
  table : ∀ p i j → pred p i j ≡ true
  table p i j = at (pred p i) (at (λ i → every xs (pred p i)) (at (λ k → every xs (λ i → every xs (pred k i))) refl p) i) j
  use : pred p i j ≡ true → t p i ≡ true → t p j ≡ true → t i j ≡ false
  use h a b rewrite a | b = L.neg _ h

module Finite {X : Set} where
  all : (xs : List X) → (Slot xs → Bool) → Bool
  all [] f = true
  all (_ ∷ xs) f = P.and (f here) (all xs (λ i → f (there i)))
  at : ∀ {xs} (f : Slot xs → Bool) → all xs f ≡ true → ∀ i → f i ≡ true
  at f h here = L.lAnd _ h
  at f h (there i) = at (λ j → f (there j)) (L.rAnd _ h) i
  record Some {xs : List X} (f : Slot xs → Bool) : Set where
    constructor found
    field pos : Slot xs
          hit : f pos ≡ true
  find : ∀ xs (f : Slot xs → Bool) → S.not (all xs (λ i → S.not (f i))) ≡ true → Some f
  find [] f ()
  find (_ ∷ xs) f h with f here in t
  ... | true = found here t
  ... | false with find xs (λ i → f (there i)) h
  ...   | found i s = found (there i) s
module Ref where
  open Finite {J.Graph.X R.birthPent}
  xs = J.Graph.sites R.birthPent
  eq = J.Graph.eq R.birthPent
  test : Pos R.birthPent → Pos R.birthPent → Pos R.birthPent → Bool
  test p q i = P.and (S.not (eq (name p) (name i))) (sign R.birthPent q i)
  has : Pos R.birthPent → Pos R.birthPent → Bool
  has p q = S.not (all xs (λ i → S.not (test p q i)))
  neighbor : ∀ p q → Some (test p q)
  neighbor p q = find xs (test p q) (at (has p) (at (λ p → all xs (has p)) refl p) q)
  same : ∀ (p : Pos R.birthPent) → eq (name p) (name p) ≡ true
  same = at (λ i → eq (name i) (name i)) refl
andFalse : ∀ a {b} → b ≡ false → P.and a b ≡ false
andFalse false _ = refl
andFalse true h = h
noAny : ∀ {X : Set} xs (p : X → Bool) → (∀ i → p (name {xs = xs} i) ≡ false) → S.not (O.every xs (λ z → S.not (p z))) ≡ false
noAny xs p h = R.ap S.not (PG.every xs _ (λ i → R.ap S.not (h i)))
noFilter : ∀ {X : Set} xs (p : X → Bool) → (∀ i → p (name {xs = xs} i) ≡ false) → T.filter p xs ≡ []
noFilter [] p h = refl
noFilter (x ∷ xs) p h rewrite h here = noFilter xs p (λ i → h (there i))
module Members {X : Set} (p : X → Bool) where
  record In (xs : List X) (x : X) : Set where
    constructor inside
    field slot : Slot xs
          value : name slot ≡ x
          hit : p x ≡ true
  member : ∀ xs (i : Slot (T.filter p xs)) → In xs (name i)
  member (x ∷ xs) i with p x in px
  ... | false = keep (member xs i) where
    keep : ∀ {z} → In xs z → In (x ∷ xs) z
    keep (inside j h t) = inside (there j) h t
  ... | true = split i where
    split : ∀ (j : Slot (x ∷ T.filter p xs)) → In (x ∷ xs) (name j)
    split here = inside here refl px
    split (there j) with member xs j
    ... | inside k h t = inside (there k) h t
module Scan {X : Set} (e r : X → X → Bool) (vs : List X) (a b : X) where
  module Step = R.Step e r vs a b
  module Src = U.Source e r vs a b
  open Src.D using (g; module V)
  module Sel = U.Select (e b)
  module Good (ok : J.View.valid g ≡ true) (iso : Iso g R.birthPent) where
    live = L.rAnd V.simple ok
    rb = L.lAnd (V.represented b) (L.rAnd (V.represented a) live)
    ind : ∀ (p i j : Pos g) → sign g p i ≡ true → sign g p j ≡ true → sign g i j ≡ false
    ind p i j s t = edges i j ∙ independent (f p) (f i) (f j) (sym (edges p i) ∙ s) (sym (edges p j) ∙ t) where open Iso iso
    row : ∀ y → T.filter (e b) vs ≡ y ∷ [] → ∀ i → r b (name {xs = vs} i) ≡ r y (name i)
    row y q i = L.iffEq _ _ (L.lAnd (P.iff (r b z) (r y z)) (L.rAnd (P.iff (e b z) (e z b)) (L.at pred i represented))) where
      z = name i
      pred = λ w → P.and (P.iff (e b w) (e w b)) (P.and (P.iff (r b w) (r y w)) (P.iff (r w b) (r w y)))
      represented : O.every vs pred ≡ true
      represented = extract y q rb where
        extract : ∀ u → T.filter (e b) vs ≡ u ∷ [] → V.represented b ≡ true → O.every vs (λ w → P.and (P.iff (e b w) (e w b)) (P.and (P.iff (r b w) (r u w)) (P.iff (r w b) (r w u)))) ≡ true
        extract u eq h rewrite eq = h
    separated : ∀ i j → r b (name {xs = vs} i) ≡ true → r b (name j) ≡ true → r (name i) (name j) ≡ false
    separated i j s t with T.filter (e b) vs in q | rb
    ... | [] | ()
    ... | _ ∷ _ ∷ _ | ()
    ... | y ∷ [] | _ = ind pos i j (atSite i s) (atSite j t) where
      open Sel.One (Sel.pick vs y q)
      atSite : ∀ i → r b (name i) ≡ true → r (name pos) (name i) ≡ true
      atSite i h = R.ap (λ z → r z (name i)) value ∙ sym (row y q i) ∙ h
    module H = Members (r b)
    bank = Step.L.Read.headBank
    inside : ∀ (i j : Slot bank) → r (name i) (name j) ≡ false
    inside i j with H.member vs i | H.member vs j
    ... | H.inside k p s | H.inside l q t = sym (R.ap (r (name i)) q) ∙ sym (R.ap (λ z → r z (name l)) p) ∙ separated k l (R.ap (r b) p ∙ s) (R.ap (r b) q ∙ t)
    module Out = Step.Outside
    noDetour : ∀ y (i : Slot bank) → Out.detour a y (name i) ≡ false
    noDetour y i = andFalse (S.not (e (name i) y)) (andFalse (r a (name i)) (noAny bank (λ v → P.and (S.not (e v a)) (P.and (r (name i) v) (r v y))) (λ j → andFalse (S.not (e (name j) a)) (left (r (name i) (name j)) {r (name j) y} (inside i j))))) where
      left : ∀ t {u} → t ≡ false → P.and t u ≡ false
      left false refl = refl
    noFork : ∀ i → Out.fork a (name {xs = bank} i) ≡ false
    noFork i = andFalse (r a (name i)) (noAny bank (λ u → P.and (Out.detour a (name i) u) (Out.any (λ v → P.and (S.not (e u v)) (Out.detour a (name i) v)))) miss) where
      miss : ∀ j → P.and (Out.detour a (name i) (name j)) (Out.any (λ v → P.and (S.not (e (name j) v)) (Out.detour a (name i) v))) ≡ false
      miss j rewrite noDetour (name i) j = refl
    pivotsEmpty : Step.pivots ≡ []
    pivotsEmpty = noFilter bank _ noFork
    module A = U.Select (e a)
    module Endpoints (x y : X) (ax : T.filter (e a) vs ≡ x ∷ []) (by : T.filter (e b) vs ≡ y ∷ []) where
      module Root = A.One (A.pick vs x ax)
      module Tip = Sel.One (Sel.pick vs y by)
      simple = L.lAnd V.simple ok
      reflex : ∀ (i : Slot vs) → e (name i) (name i) ≡ true
      reflex i = L.lAnd _ (Src.rowOK simple i)
      xx = sym (R.ap (λ z → e z z) Root.value) ∙ reflex Root.pos
      yy = sym (R.ap (λ z → e z z) Tip.value) ∙ reflex Tip.pos
      eqSym : ∀ (i j : Slot vs) → e (name i) (name j) ≡ e (name j) (name i)
      eqSym i j = L.iffEq _ _ (L.lAnd (P.iff (e u v) (e v u)) (L.at (Src.symRow u) j (L.rAnd (S.not (r u u)) (L.rAnd (e u u) (Src.rowOK simple i))))) where
        u = name i
        v = name j
      resolves : ∀ {zs} → V.distinct zs ≡ true → ∀ (i j : Slot zs) → (∀ (k l : Slot zs) → e (name k) (name l) ≡ e (name l) (name k)) → e (name i) (name j) ≡ true → i ≡ j
      resolves d here here sy hit = refl
      resolves {u ∷ us} d here (there j) sy hit = absurd (C.no (sym (miss j) ∙ hit)) where
        miss = L.Cut.miss e r u u [] u {us} d
      resolves {u ∷ us} d (there i) here sy hit = absurd (C.no (sym (L.Cut.miss e r u u [] u {us} d i) ∙ sy here (there i) ∙ hit))
      resolves {u ∷ us} d (there i) (there j) sy hit = R.ap there (resolves (L.rAnd (S.not (V.member u us)) d) i j (λ k l → sy (there k) (there l)) hit)
      liveEq = λ (i j : Slot vs) → resolves (L.lAnd (V.distinct vs) simple) i j eqSym
      keep : X → Bool
      keep = λ z → P.or (e a z) (P.or (e b z) (Step.some Step.pivots (r z)))
      module M = Members keep
      module Bank = Step.Bank
      pred : X → Bool
      pred = λ z → P.and (S.not (P.or (e z a) (e z x))) (P.and (r y z) (S.not (Bank.fork y z)))
      none : ∀ (j : Slot Step.support) → pred (name j) ≡ false
      none j with M.member vs j
      ... | M.inside k q h = proof (name j) k q h where
        proof : ∀ z (i : Slot vs) → name i ≡ z → keep z ≡ true → pred z ≡ false
        proof .(name i) i refl h with e a (name i) in s | e b (name i) in t
        ... | true | _ rewrite Root.unique i s | Root.value | xx with e x a
        ...   | true = refl
        ...   | false = refl
        proof .(name i) i refl h | false | true rewrite Tip.unique i t | Tip.value | sym Tip.value | Src.simpleAt simple Tip.pos with P.or (e (name Tip.pos) a) (e (name Tip.pos) x)
        ...   | true = refl
        ...   | false = refl
        proof .(name i) i refl h | false | false rewrite pivotsEmpty = absurd (C.no h)
      walk : ∀ z fuel → Step.walk (z ∷ fuel) x y ≡ O.done (y ∷ [])
      walk z fuel with Bank.fork a y
      ... | true = refl
      ... | false rewrite noFilter Step.support pred none = refl
      outward : Step.some vs (λ z → P.and (S.not (e x z)) (r y z)) ≡ true
      outward with Ref.neighbor (Iso.f iso Root.pos) (Iso.f iso Tip.pos)
      ... | Finite.found k t = yes (O.every vs neg) refl where
        i = Iso.inv iso k
        p = Iso.f iso Root.pos
        q = Iso.f iso Tip.pos
        h = Iso.right iso k
        neq = L.neg _ (L.lAnd (S.not (Ref.eq (name p) (name k))) t)
        edge = L.rAnd (S.not (Ref.eq (name p) (name k))) t
        red : r y (name i) ≡ true
        red = sym (R.ap (λ z → r z (name i)) Tip.value) ∙ Iso.edges iso Tip.pos i ∙ R.ap (sign R.birthPent q) h ∙ edge
        diff : e x (name i) ≡ false
        diff with e x (name i) in v
        ... | false = refl
        ... | true = absurd (C.no (sym neq ∙ R.ap (λ l → Ref.eq (name p) (name l)) (sym pk) ∙ Ref.same p)) where
          pk = R.ap (Iso.f iso) (liveEq Root.pos i (R.ap (λ z → e z (name i)) Root.value ∙ v)) ∙ h
        neg : X → Bool
        neg z = S.not (P.and (S.not (e x z)) (r y z))
        miss : neg (name i) ≡ false
        miss rewrite diff | red = refl
        yes : ∀ u → O.every vs neg ≡ u → S.not u ≡ true
        yes false _ = refl
        yes true all = absurd (C.no (sym miss ∙ L.at neg i all))
      full : ∀ zs → Slot zs → Step.walk zs x y ≡ O.done (y ∷ [])
      full (z ∷ zs) _ = walk z zs
      raw : R.rawDown g ≡ J.to (J.graph X e r (x ∷ y ∷ []) (J.arc x y))
      raw rewrite ax | by | outward | full vs Root.pos = refl
