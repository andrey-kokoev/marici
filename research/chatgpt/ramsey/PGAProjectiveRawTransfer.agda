{-# OPTIONS --safe --cubical #-}
module PGAProjectiveRawTransfer where

open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import Agda.Builtin.Bool
open import PGAAbstractJourney
open import PGAProjectiveSiteTransfer using (Rows; nil; cons; module Transfer)
import PGARootProjection as R
import PGAInheritedRelation as I
import ReflectedPGACarrier as C
import PGAMarkedReflection as M

module Proof (π ρ : Plane) where
  module P = Plane π
  module Q = Plane ρ
  module T = Transfer π ρ
  module Pair (Pt : P.Point → Q.Point → Set) (Ln : P.Line → Q.Line → Set) where
    module L = T.Law Pt Ln
    Four = λ (a : P.Point → P.Point → P.Point → P.Point → Bool) (b : Q.Point → Q.Point → Q.Point → Q.Point → Bool) → ∀ {x X y Y z Z w W} → Pt x X → Pt y Y → Pt z Z → Pt w W → a x y z w ≡ b X Y Z W
    module Frame (o : L.Ops) (p q : P.Point) (u v : Q.Point) (a : Pt p u) (b : Pt q v)
      {rest rest′} (rs : Rows Pt rest rest′) (r : Walk.Rel π) (s : Walk.Rel ρ)
      (source : ∀ {x X y Y} → Pt x X → Pt y Y → r x y ≡ s X Y)
      (metric : Four P.congruent Q.congruent) (parallel : Four P.parallel Q.parallel)
      (strip : ∀ {x X y Y z Z} → Pt x X → Pt y Y → Pt z Z → P.strip x y z ≡ Q.strip X Y Z) where
      module A = R.Root P.same P.join P.mirror P.congruent P.parallel P.strip p q rest r
      module B = R.Root Q.same Q.join Q.mirror Q.congruent Q.parallel Q.strip u v rest′ s
      module S = L.Proof o
      open L.Ops o
      poly = cons a (cons b rs)
      hinges = S.lines b (S.close rs a)
      one : ∀ {ls ms x X} → Rows Ln ls ms → Pt x X → A.K.T.oneLive ls x ≡ B.K.T.oneLive ms X
      one nil z = refl
      one (cons l ls) z rewrite S.has poly (mirror l z) | one ls z = refl
      live : ∀ {x X} → Pt x X → A.K.T.live x ≡ B.K.T.live X
      live z rewrite S.has poly z | one hinges z = refl
      iden : ∀ {x X y Y} → Pt x X → Pt y Y → A.K.T.identity x y ≡ B.K.T.identity X Y
      iden {X = X} {Y = Y} x y rewrite S.has poly x | S.has poly y with C.and (B.K.G.has B.K.T.poly X) (B.K.G.has B.K.T.poly Y)
      ... | true = source x y
      ... | false = refl
      prefix : ∀ {ls ms i j k m x X y Y} f g → Rows Ln ls ms → Pt i j → Pt k m → (∀ {z Z} → Pt z Z → Pt (f z) (g Z)) → Pt x X → Pt y Y → A.K.T.prefixes ls i k f x y ≡ B.K.T.prefixes ms j m g X Y
      prefix f g nil i k h x y = refl
      prefix {j = j} {m = m} f g (cons {y = l} l′ ls) i k h x y rewrite live (mirror l′ i) | live (mirror l′ k) with C.and (B.K.T.live (Q.mirror l j)) (B.K.T.live (Q.mirror l m))
      ... | false = refl
      ... | true rewrite iden (h (mirror l′ x)) (h (mirror l′ y)) | prefix _ _ ls (mirror l′ i) (mirror l′ k) (λ z → h (mirror l′ z)) x y = refl
      starts : ∀ {ls ms x X y Y} → Rows Ln ls ms → Pt x X → Pt y Y → A.K.T.starts ls x y ≡ B.K.T.starts ms X Y
      starts nil x y = refl
      starts (cons l ls) x y rewrite prefix (λ z → z) (λ z → z) (cons l ls) a b (λ z → z) x y | starts ls x y = refl
      base : ∀ {x X y Y} → Pt x X → Pt y Y → A.K.T.relation x y ≡ B.K.T.relation X Y
      base {X = X} {Y = Y} x y rewrite compare x y | live x | live y with Q.same X Y | C.and (B.K.T.live X) (B.K.T.live Y)
      ... | false | true rewrite metric a b x y | iden x y | starts hinges x y with Q.congruent u v X Y
      ...   | true rewrite source a b = refl
      ...   | false = refl
      base x y | true | _ = refl
      base x y | false | false = refl
      sources : ∀ {x X ls ms} → Pt x X → Rows Ln ls ms → Rows Pt (A.K.sources x ls) (B.K.sources X ms)
      sources x nil = nil
      sources {X = X} x (cons {y = l} z t) rewrite S.has poly (mirror z x) with B.K.G.has B.K.T.poly (Q.mirror l X)
      ... | true = cons (mirror z x) (sources x t)
      ... | false = sources x t
      fold : ∀ {xs ys} f g → Rows Pt xs ys → (∀ {x X} → Pt x X → f x ≡ g X) → A.K.fold f xs ≡ B.K.fold g ys
      fold f g nil h = refl
      fold f g (cons x t) h rewrite h x | fold f g t h = refl
      rule : ∀ {x X y Y i J k K} → Pt x X → Pt y Y → Pt i J → Pt k K →
        A.K.rule x y i k ≡ B.K.rule X Y J K
      rule {J = j} {K = k} x y i t rewrite compare i t with Q.same j k
      ... | true = refl
      ... | false rewrite source i t | base i x | base i y | base t x | base t y = refl
      hinge : ∀ {x X y Y} → Pt x X → Pt y Y → A.K.extra x y ≡ B.K.extra X Y
      hinge {x} {X} {y} {Y} i j rewrite compare i j | S.has poly i | S.has poly j with C.or (Q.same X Y) (C.or (B.K.G.has B.K.T.poly X) (B.K.G.has B.K.T.poly Y))
      ... | true = refl
      ... | false = fold (λ z → A.K.fold (A.K.rule x y z) (A.K.sources y A.K.T.hinges)) (λ z → B.K.fold (B.K.rule X Y z) (B.K.sources Y B.K.T.hinges)) (sources i hinges) (λ {z} {Z} t → fold (A.K.rule x y z) (B.K.rule X Y Z) (sources j hinges) (rule i j t))
      colored : ∀ c → A.colored c ≡ B.colored c
      colored true = source a b
      colored false rewrite source a b = refl
      copy : ∀ {l L x X} → Ln l L → Pt x X → A.copy l x ≡ B.copy L X
      copy {L = l} {X = X} z t rewrite S.has poly (mirror z t) with B.K.G.has B.K.T.poly (Q.mirror l X)
      ... | false = refl
      ... | true rewrite compare a (mirror z a) | parallel a b a (mirror z a) with Q.same u (Q.mirror l u) | Q.parallel u v u (Q.mirror l u)
      ...   | true | _ = source a (mirror z t)
      ...   | false | true rewrite strip a (mirror z a) t = colored (Q.strip u (Q.mirror l u) X)
      ...   | false | false rewrite parallel a b (mirror z a) t = colored (Q.parallel u v (Q.mirror l u) X)
      row : ∀ {ls ms x X} → Rows Ln ls ms → Pt x X → A.row ls x ≡ B.row ms X
      row nil t = refl
      row (cons z zs) t rewrite copy z t | row zs t = refl
      outside : ∀ {x X} → Pt x X → A.outside x ≡ B.outside X
      outside {X = X} t rewrite S.has poly t with B.K.G.has B.K.T.poly X
      ... | true = refl
      ... | false = row hinges t
      extra : ∀ {x X y Y} → Pt x X → Pt y Y → A.extra x y ≡ B.extra X Y
      extra {X = X} {Y = Y} i j rewrite compare i a | compare j a with Q.same X u | Q.same Y u
      ... | true | _ = outside j
      ... | false | true = outside i
      ... | false | false = refl
      raw : ∀ {x X y Y} → Pt x X → Pt y Y → A.relation x y ≡ B.relation X Y
      raw i j rewrite base i j | hinge i j | extra i j = refl
