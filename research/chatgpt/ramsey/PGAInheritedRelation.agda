{-# OPTIONS --safe --cubical #-}
module PGAInheritedRelation where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Equality
open import Agda.Builtin.Nat using (Nat; zero; suc; _+_)
import PGAMarkedReflection as M
import PGABoundaryReadback as B
import PGASupportJourney as J
import ReflectedPGACarrier as C

-- A relation contains independent positive and negative evidence. Missing is
-- not blue. Disagreement remains visible and cannot be resolved by row order.
record Evidence : Set where
  constructor ev
  field red blue : Bool
missing = ev false false
yes = ev true false
no = ev false true
merge : Evidence → Evidence → Evidence
merge (ev a b) (ev c d) = ev (C.or a c) (C.or b d)

-- Abstract operations: join, reflection, equality and congruence of segments.
-- Only the input polygon, its relation, the directed mark and query are read.
module Grow {X L : Set} (eq : X → X → Bool) (join : X → X → L)
            (mirror : L → X → X) (congruent : X → X → X → X → Bool) where
  Rel = X → X → Evidence
  has : List X → X → Bool
  has [] x = false
  has (z ∷ zs) x = C.or (eq z x) (has zs x)
  lines : X → List X → List L
  lines a [] = []
  lines a (b ∷ bs) = join a b ∷ lines b bs
  close : List X → X → List X
  close [] p = p ∷ []
  close (z ∷ zs) p = z ∷ close zs p

  module FromHinges (p q : X) (rest : List X) (src : Rel) (hs : List L) where
    poly = p ∷ q ∷ rest
    hinges = hs
    oneLive : List L → X → Bool
    oneLive [] x = false
    oneLive (l ∷ ls) x = C.or (has poly (mirror l x)) (oneLive ls x)
    live : X → Bool
    live x = C.or (has poly x) (oneLive hinges x)
    identity : Rel
    identity u v with C.and (has poly u) (has poly v)
    ... | true = src u v
    ... | false = missing

    -- Carry the mark forwards and compose the inverse action on the query.
    -- The first unavailable mark stops this entire sequence, not just one word.
    prefixes : List L → X → X → (X → X) → Rel
    prefixes [] a b undo u v = missing
    prefixes (l ∷ ls) a b undo u v with C.and (live a′) (live b′)
      where a′ = mirror l a; b′ = mirror l b
    ... | false = missing
    ... | true = merge (identity (undo′ u) (undo′ v)) (prefixes ls (mirror l a) (mirror l b) undo′ u v)
      where undo′ = λ z → undo (mirror l z)
    starts : List L → Rel
    starts [] u v = missing
    starts ls@(l ∷ next) u v = merge (prefixes ls p q (λ z → z) u v) (starts next u v)
    relation : Rel
    relation u v with eq u v | C.and (live u) (live v)
    ... | false | true = merge (identity u v) (merge (starts hinges u v) metric) where
      metric : Evidence
      metric with congruent p q u v
      ... | true = src p q
      ... | false = missing
    ... | _ | _ = missing

  module From (p q : X) (rest : List X) (src : Rel) = FromHinges p q rest src (lines q (close rest p))

-- Concrete coordinate check. Copy facts come from the marked input cycle.
-- No peak chart, completion, label search, or peak pair table enters relation.
open M using (Point; Line; _*_)
sameLength : Point → Point → Point → Point → Bool
sameLength a b c d = C.eq (B.d2 a b * B.sq (Point.w c * Point.w d))
                          (B.d2 c d * B.sq (Point.w a * Point.w b))
module G = Grow M.same M.join M.mirror sameLength
module Seed (p q : Point) (rest : List Point) where
  adjacent : Point → List Point → Point → Point → Bool
  adjacent a [] u v = false
  adjacent a (b ∷ bs) u v = C.or (C.or (C.and (M.same u a) (M.same v b)) (C.and (M.same v a) (M.same u b))) (adjacent b bs u v)
  source : G.Rel
  source u v with M.same u v | C.and (M.contains poly u) (M.contains poly v) | adjacent p (q ∷ G.close rest p) u v
    where poly = p ∷ q ∷ rest
  ... | false | true | true = yes
  ... | false | true | false = no
  ... | _ | _ | _ = missing
  module Top = G.From p q rest source
module S = Seed M.p M.q M.rest

-- Audit helpers enumerate pairs only in the PROOF, not in the predictor.
module Audit {X : Set} where
  tally : (X → X → Nat) → List X → Nat
  tally f [] = zero
  tally f (x ∷ xs) = row xs + tally f xs where
    row : List X → Nat
    row [] = zero
    row (y ∷ ys) = f x y + row ys
  val : Evidence → Nat
  val (ev true false) = 1
  val (ev false true) = 1
  val (ev false false) = 0
  val (ev true true) = 137  -- any conflict alone exceeds the claimed total

known : Audit.tally (λ x y → Audit.val {Point} (S.Top.relation x y)) M.expected ≡ 51
known = refl

-- Lower relations are induced restrictions; a cut must not repaint the seed.
restrict : List Point → G.Rel → G.Rel
restrict xs r x y with C.and (M.contains xs x) (M.contains xs y)
... | true = r x y
... | false = missing

sameE : Evidence → Evidence → Bool
sameE (ev a b) (ev c d) = C.and (bit a c) (bit b d) where
  bit : Bool → Bool → Bool
  bit true z = z
  bit false true = false
  bit false false = true

agrees : List Point → G.Rel → G.Rel → Bool
agrees xs r s = M.all (λ x → M.all (λ y → sameE (r x y) (s x y)) xs) xs

open import Agda.Builtin.Maybe
module Tour (p q : Point) where
  -- Cut from the CURRENT sites and relation. Failed readback has no default.
  back : G.Rel → Maybe (List Point) → G.Rel
  back r nothing = λ _ _ → missing
  back r (just rest) = restrict (p ∷ q ∷ rest) r
  round : List Point → G.Rel → G.Rel
  round rest r = back T.relation (B.read p q sites) where
    module T = G.From p q rest r
    sites = J.unique (B.up p q rest)

module T = Tour M.p M.q
seedSites = M.p ∷ M.q ∷ M.rest
first = T.round M.rest S.source
second = T.round M.rest first
seed-restored : agrees seedSites first S.source ≡ true
seed-restored = refl
seed-restored-twice : agrees seedSites second S.source ≡ true
seed-restored-twice = refl

-- Compare all ordered peak pairs, including undefined and diagonal values.
module Rebuilt = G.From M.p M.q M.rest first
peak-restored : agrees M.expected Rebuilt.relation S.Top.relation ≡ true
peak-restored = refl
module RebuiltTwice = G.From M.p M.q M.rest second
peak-restored-twice : agrees M.expected RebuiltTwice.relation S.Top.relation ≡ true
peak-restored-twice = refl
swap : agrees M.expected S.Top.relation (λ x y → S.Top.relation y x) ≡ true
swap = refl
