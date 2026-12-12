{-# OPTIONS --safe --cubical #-}
module PGALocalTestTransfer where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import PGAAbstractJourney
open import PGAProjectiveSiteTransfer using (Rows; nil; cons; module Transfer)
import PGAFrameNearestLaw as N
import PGAFrameReturnLaw as R
import PGAMarkedReflection as M
import ReflectedPGACarrier as C

carry : ∀ {a b c : Bool} → a ≡ b → a ≡ c → b ≡ c
carry refl e = e

module Law (π ρ : Plane) (Pt : Plane.Point π → Plane.Point ρ → Set) (Ln : Plane.Line π → Plane.Line ρ → Set) where
  module P = Plane π
  module Q = Plane ρ
  module A = Walk π
  module B = Walk ρ
  module T = Transfer.Law π ρ Pt Ln
  module Proof (o : T.Ops) where
    module S = T.Proof o
    open T.Ops o
    inside : ∀ {xs ys us vs} → Rows Pt xs ys → Rows Pt us vs → M.all (A.G.has xs) us ≡ M.all (B.G.has ys) vs
    inside t nil = refl
    inside t (cons a s) rewrite S.has t a | inside t s = refl
    marks : ∀ {p q u v xs ys} → Pt p u → Pt q v → Rows Pt xs ys → A.marked p q xs ≡ B.marked u v ys
    marks a b t rewrite compare a b | S.has t a | S.has t b = refl

    -- An anchor names one occurrence, not an arbitrary equal representative.
    data Anchor (w : P.Point) (W : Q.Point) : List P.Point → List Q.Point → Set where
      here : ∀ {x y xs ys} → x ≡ w → y ≡ W → Anchor w W (x ∷ xs) (y ∷ ys)
      next : ∀ {x y xs ys} → Anchor w W xs ys → Anchor w W (x ∷ xs) (y ∷ ys)

    -- A strict source winner cannot occur at a different copy of w. We
    -- only need this when the designated occurrence is not the first one.
    module Scan (test : P.Point → Bool) (test′ : Q.Point → Bool) {p u w W}
      (orig : Pt p u) (win : Pt w W)
      (pred : ∀ {x y} → Pt x y → test x ≡ test′ y)
      (dist : ∀ {a b c x y z} → Pt a x → Pt b y → Pt c z → P.closer a b c ≡ Q.closer x y z)
      (eligible : test w ≡ true) (away : P.same p w ≡ false) where
      module F = N.Theorem.Scan π test p w
      module G = N.Theorem.Scan ρ test′ u W
      other : ∀ {x y} → Pt x y → F.Other x → G.Other y
      other x (F.outside e) = G.outside (carry (pred x) e)
      other x (F.origin e) = G.origin (carry (compare orig x) e)
      other x (F.farther a b) = G.farther (carry (dist orig win x) a) (carry (dist orig x win) b)
      others : ∀ {xs ys} → Rows Pt xs ys → F.Others xs → G.Others ys
      others nil F.nil = G.nil
      others (cons x t) (F.cons a s) = G.cons (other x a) (others t s)
      data Void : Set where
      elim : ∀ {X : Set} → Void → X
      elim ()
      clash : true ≡ false → Void
      clash ()
      bad : F.Other w → Void
      bad (F.outside e) = clash (carry eligible e)
      bad (F.origin e) = clash (carry e away)
      bad (F.farther a b) = clash (carry a b)
      absent : ∀ {xs ys} → Anchor w W xs ys → F.Others xs → Void
      absent (here refl _) (F.cons a _) = bad a
      absent (next i) (F.cons _ s) = absent i s
      winner : ∀ {xs ys} → Rows Pt xs ys → Anchor w W xs ys → F.Winner xs → G.Winner ys
      winner (cons x t) (here _ refl) (F.here a b s) = G.here (carry (pred x) a) (carry (compare orig x) b) (others t s)
      winner (cons x t) (here refl _) (F.later a _) = elim (bad a)
      winner (cons x t) (next i) (F.here _ _ s) = elim (absent i s)
      winner (cons x t) (next i) (F.later a s) = G.later (other x a) (winner t i s)

    -- Images end in the unmodified seed. unique keeps the last occurrence.
    prefix : ∀ {w W xs ys as bs} → Rows Pt as bs → Rows Pt xs ys → Anchor w W (A.unique xs) (B.unique ys) → Anchor w W (A.unique (as M.++ xs)) (B.unique (bs M.++ ys))
    prefix nil t i = i
    prefix {xs = xs} {ys} (cons {x} {y} {as} {bs} a s) t i with A.G.has (as M.++ xs) x | B.G.has (bs M.++ ys) y | S.has (S.append s t) a
    ... | true | true | refl = prefix s t i
    ... | false | false | refl = next (prefix s t i)
    images : ∀ {w W xs ys ls ms} → Rows Pt xs ys → Rows Ln ls ms → Anchor w W (A.unique xs) (B.unique ys) → Anchor w W (A.unique (A.images xs ls)) (B.unique (B.images ys ms))
    images t nil i = i
    images t (cons l s) i = prefix (S.copy l t) (S.images t s) (images t s i)

    data Fresh : List P.Point → Set where
      nil : Fresh []
      cons : ∀ {x xs} → A.G.has xs x ≡ false → Fresh xs → Fresh (x ∷ xs)
    retained : ∀ {w W xs ys} → Rows Pt xs ys → Fresh xs → Anchor w W xs ys → Anchor w W (A.unique xs) (B.unique ys)
    retained (cons {x} {y} {xs} {ys} a t) (cons e f) i with A.G.has xs x | B.G.has ys y | S.has t a | e
    ... | false | false | refl | refl with i
    ...   | here x y = here x y
    ...   | next j = next (retained t f j)

    Four : (P.Point → P.Point → P.Point → P.Point → Bool) → (Q.Point → Q.Point → Q.Point → Q.Point → Bool) → Set
    Four f g = ∀ {a b c d x y z v} → Pt a x → Pt b y → Pt c z → Pt d v → f a b c d ≡ g x y z v
    module Reads (per : Four P.perp Q.perp) (par : Four P.parallel Q.parallel) (cong : Four P.congruent Q.congruent)
      (dist : ∀ {a b c x y z} → Pt a x → Pt b y → Pt c z → P.closer a b c ≡ Q.closer x y z)
      {p q r s n u v R′ S′ N′} (a : Pt p u) (b : Pt q v) (r₀ : Pt r R′) (s₀ : Pt s S′) (n₀ : Pt n N′) where
      wing : ∀ {x y} → Pt x y → C.and (P.parallel p q n x) (P.congruent p x q x) ≡ C.and (Q.parallel u v N′ y) (Q.congruent u y v y)
      wing x rewrite par a b n₀ x | cong a x b x = refl
      module F = N.Theorem.Boundary π p q r s n
      module G = N.Theorem.Boundary ρ u v R′ S′ N′
      ready : ∀ {test o w xs} → N.Theorem.Scan.Winner π test o w xs → test w ≡ true
      ready (N.Theorem.Scan.here a b _) = a
      ready (N.Theorem.Scan.later _ t) = ready t
      apart : ∀ {test o w xs} → N.Theorem.Scan.Winner π test o w xs → P.same o w ≡ false
      apart (N.Theorem.Scan.here a b _) = b
      apart (N.Theorem.Scan.later _ t) = apart t
      recover : ∀ {xs ys} → Rows Pt xs ys → Anchor r R′ xs ys → Anchor s S′ xs ys → Anchor n N′ xs ys → F.N.Winner xs xs → F.R.Winner xs xs → F.S.Winner xs xs → B.read u v ys ≡ just (R′ ∷ S′ ∷ N′ ∷ [])
      recover {xs} {ys} t i j k wn wr ws = G.recover ys (H.winner t k wn) (J.winner t i wr) (K.winner t j ws) where
        module H = Scan _ _ a n₀ (per a b a) dist (ready wn) (apart wn)
        module J = Scan _ _ b r₀ (per a b b) dist (ready wr) (apart wr)
        module K = Scan _ _ n₀ s₀ wing dist (ready ws) (apart ws)
