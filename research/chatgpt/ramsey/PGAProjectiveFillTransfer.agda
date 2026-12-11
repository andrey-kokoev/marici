{-# OPTIONS --safe --cubical #-}
module PGAProjectiveFillTransfer where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.List
open import Agda.Builtin.Nat using (Nat; suc; zero; _+_)
open import PGAAbstractJourney
open import PGAProjectiveSiteTransfer using (Rows; cons; nil; module Transfer)
import PGAMarkedReflection as M
import PGAInheritedRelation as I
import PGAClosedJourney as D
import PGALocalOrderLaw as O
import PGAPartnerClosure as K
import PGAProjectiveRawTransfer as Raw
import ReflectedPGACarrier as C

module Law (π ρ : Plane) (Pt : Plane.Point π → Plane.Point ρ → Set) (Ln : Plane.Line π → Plane.Line ρ → Set) where
  module L = Transfer.Law π ρ Pt Ln
  module A = Walk π
  module B = Walk ρ
  module P = Plane π
  module Q = Plane ρ
  cong : ∀ {U V : Set} (f : U → V) {x y} → x ≡ y → f x ≡ f y
  cong f refl = refl
  size : ∀ {xs ys} → Rows Pt xs ys → A.length xs ≡ B.length ys
  size nil = refl
  size (cons a t) = cong suc (size t)
  fuel : ∀ n → A.limit n ≡ B.limit n
  fuel zero = refl
  fuel (suc n) = cong (n +_) (fuel n)
  Agree : A.Rel → B.Rel → Set
  Agree r s = ∀ {x X y Y} → Pt x X → Pt y Y → r x y ≡ s X Y
  row : ∀ r s → Agree r s → ∀ {x X zs ws} → Pt x X → Rows Pt zs ws → M.map (r x) zs ≡ M.map (s X) ws
  row r s e a nil = refl
  row r s e a (cons b bs) rewrite e a b | row r s e a bs = refl
  encode : ∀ {xs ys zs ws} r s → Agree r s → Rows Pt xs ys → Rows Pt zs ws → M.map (λ x → M.map (r x) zs) xs ≡ M.map (λ y → M.map (s y) ws) ys
  encode r s e nil t = refl
  encode r s e (cons a as) t rewrite row r s e a t | encode r s e as t = refl
  module Proof (o : L.Ops) where
    open L.Ops o
    module S = L.Proof o
    index : ∀ {x X xs ys} → Pt x X → Rows Pt xs ys → A.index x xs ≡ B.index X ys
    index i nil = refl
    index {X = X} i (cons {y = Y} j t) rewrite compare i j with Q.same X Y
    ... | true = refl
    ... | false = cong suc (index i t)
    pair : ∀ {p P q Q x X y Y} → Pt p P → Pt q Q → Pt x X → Pt y Y → A.pair p q x y ≡ B.pair P Q X Y
    pair a b i j rewrite compare a i | compare b j | compare b i | compare a j = refl
    adj : ∀ {p P xs ys x X y Y} → Pt p P → Rows Pt xs ys → Pt x X → Pt y Y → A.adjacent p xs x y ≡ B.adjacent P ys X Y
    adj a nil i j = refl
    adj a (cons b t) i j rewrite pair a b i j | adj b t i j = refl
    cycle : ∀ {p u q v xs ys} → Pt p u → Pt q v → Rows Pt xs ys → ∀ e → Agree (A.cycle p q xs e) (B.cycle u v ys e)
    cycle {u = u} {v = v} {ys = ys} a b t e {X = X} {Y = Y} i j rewrite compare i j | S.has (cons a (cons b t)) i | S.has (cons a (cons b t)) j with Q.same X Y | C.and (B.G.has (u ∷ v ∷ ys) X) (B.G.has (u ∷ v ∷ ys) Y)
    ... | true | _ = refl
    ... | false | false = refl
    ... | false | true rewrite adj a (cons b (S.close t a)) i j with B.adjacent u (v ∷ B.G.close ys u) X Y
    ...   | true = refl
    ...   | false with e
    ...     | I.ev _ _ = refl
    deliver : ∀ {xs ys} r s → Rows Pt xs ys → Agree r s → ∀ t → Agree (A.deliver xs r t) (B.deliver ys s t)
    deliver r s ls h t {X = X} {Y = Y} i j rewrite h i j with s X Y
    ... | I.ev true b = refl
    ... | I.ev false true = refl
    ... | I.ev false false rewrite compare i j with Q.same X Y
    ...   | true = refl
    ...   | false rewrite index i ls | index j ls = refl
    run : Nat → Nat → Nat → Nat → K.Table → K.Table
    run k n steps root t = D.Iterate.go (O.Pass.pass k vs) (D.zipEq (D.zipEq I.sameE)) steps (K.Pass.table vs t (O.Pass.partner k vs t root)) where vs = K.range n
    fill : ∀ {p u xs ys} k r s → Pt p u → Rows Pt xs ys → Agree r s → Agree (A.fill k p xs r) (B.fill k u ys s)
    fill {p} {u} {xs} {ys} k r s a ls h {x} {X} {y} {Y} i j = bridge left right tables where
      left = run k (A.length xs) (A.limit (A.length xs)) (A.index p xs) (M.map (λ x → M.map (r x) xs) xs)
      right = run k (B.length ys) (B.limit (B.length ys)) (B.index u ys) (M.map (λ y → M.map (s y) ys) ys)
      tables : left ≡ right
      tables rewrite size ls | index a ls | encode r s h ls ls = cong (λ z → run k (B.length ys) z (B.index u ys) (M.map (λ y → M.map (s y) ys) ys)) (fuel (B.length ys))
      bridge : ∀ t v → t ≡ v → A.deliver xs r t x y ≡ B.deliver ys s v X Y
      bridge t .t refl = deliver r s ls h t i j

    -- Keep the three ordered lists abstract so checking this theorem does
    -- not evaluate the closure on a symbolic five- or seventeen-site list.
    module Frame (p q : P.Point) (u v : Q.Point) (a : Pt p u) (b : Pt q v)
                 {rest rest′ poly poly′ xs ys} (rs : Rows Pt rest rest′)
                 (ps : Rows Pt poly poly′) (sites : Rows Pt xs ys) where
      module Pair = Raw.Proof.Pair π ρ Pt Ln
      module Growth (metric : Pair.Four P.congruent Q.congruent)
                    (par : Pair.Four P.parallel Q.parallel)
                    (strip : ∀ {x X y Y z Z} → Pt x X → Pt y Y → Pt z Z → P.strip x y z ≡ Q.strip X Y Z) where
        -- These are the two fill expressions from the polygon and peak
        -- branches of Frame.up. The segment first reads its marked pair.
        edge = segmentBit
        e = edge (A.pair p q p q)
        E = edge (B.pair u v u v)
        src : A.Rel
        src = A.polygonOn p q rest poly (A.segmentRel p q)
        dst : B.Rel
        dst = B.polygonOn u v rest′ poly′ (B.segmentRel u v)
        pentagon : Agree src dst
        pentagon = match e E (cong edge (pair a b a b)) where
          match : ∀ z w → z ≡ w → Agree (A.fill 3 p poly (A.cycle p q rest z)) (B.fill 3 u poly′ (B.cycle u v rest′ w))
          match z .z refl = fill 3 (A.cycle p q rest z) (B.cycle u v rest′ z) a ps (cycle a b rs z)
        module G = Pair.Frame o p q u v a b rs src dst pentagon metric par strip
        peakA : A.Rel
        peakA = A.reflectedOn p q rest xs src
        peakB : B.Rel
        peakB = B.reflectedOn u v rest′ ys dst
        completed : Agree peakA peakB
        completed = fill 4 G.A.relation G.B.relation a sites G.raw
        result : M.map (λ x → M.map (peakA x) xs) xs ≡ M.map (λ y → M.map (peakB y) ys) ys
        result = encode peakA peakB completed sites sites
