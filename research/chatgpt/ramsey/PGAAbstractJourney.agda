{-# OPTIONS --safe --cubical #-}
module PGAAbstractJourney where

open import Agda.Builtin.Bool
open import Agda.Builtin.Nat using (Nat; zero; suc)
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
import ReflectedPGACarrier as C
import PGAMarkedReflection as Lists using (map; all; _++_)
import PGAInheritedRelation as I
import PGARootProjection as R
import PGAPartnerClosure as K
import PGALocalOrderLaw as Law
import PGAClosedJourney as D using (module Iterate; zipEq)
open I using (Evidence; missing; yes; no; ev)

-- Operations of a metric projective plane on its finite patch. Turn the
-- directed segment by a signed right angle about its first endpoint.
-- No boundary reader, pair relation, or growth operation is a parameter.
record Plane : Set₁ where
  field Point Line : Set
        same : Point → Point → Bool
        join : Point → Point → Line
        mirror : Line → Point → Point
        congruent parallel perp : Point → Point → Point → Point → Bool
        closer strip : Point → Point → Point → Bool
        turn : Bool → Point → Point → Point
        midpoint : Point → Point → Point

segmentBit : Bool → Evidence
segmentBit true = yes
segmentBit false = missing

-- Separate support tests from the (potentially expensive) relation builders.
selectUp : ∀ {X Z : Set} → Bool → Bool → Maybe Z → (Z → Bool) → X → (Z → X) → Maybe X
selectUp false _ _ _ _ _ = nothing
selectUp true true _ _ s _ = just s
selectUp true false nothing _ _ _ = nothing
selectUp true false (just z) ok _ build with ok z
... | true = just (build z)
... | false = nothing

module Walk (plane : Plane) where
  open Plane plane
  module G = I.Grow same join mirror congruent
  Rel = G.Rel
  data Mark : Set where
    bare : Mark
    arc : Point → Point → Mark
  record State : Set where
    constructor state
    field mark : Mark
          sites : List Point
          obs : Rel
  blank : Rel
  blank _ _ = missing
  start = state bare [] blank

  data Min : Set where
    empty : Min
    best : Point → Bool → Min
  insert : Point → Point → Min → Min
  insert o x empty = best x true
  insert o x (best y ok) with closer o x y | closer o y x
  ... | true | _ = best x true
  ... | false | true = best y ok
  ... | false | false = best y (C.and ok (same x y))
  nearest : (Point → Bool) → Point → List Point → Min
  nearest test o [] = empty
  nearest test o (x ∷ xs) with test x | same o x
  ... | true | false = insert o x (nearest test o xs)
  ... | _ | _ = nearest test o xs
  read : Point → Point → List Point → Maybe (List Point)
  read p q xs with nearest (perp p q p) p xs | nearest (perp p q q) q xs
  ... | best a true | best r true with nearest (λ z → C.and (parallel p q a z) (congruent p z q z)) a xs
  ...   | best s true = just (r ∷ s ∷ a ∷ [])
  ...   | _ = nothing
  read p q xs | _ | _ = nothing
  unique : List Point → List Point
  unique [] = []
  unique (z ∷ zs) with G.has zs z
  ... | true = unique zs
  ... | false = z ∷ unique zs
  images : List Point → List Line → List Point
  images poly [] = poly
  images poly (l ∷ ls) = Lists.map (mirror l) poly Lists.++ images poly ls
  pair : Point → Point → Point → Point → Bool
  pair a b x y = C.or (C.and (same a x) (same b y)) (C.and (same a y) (same b x))
  adjacent : Point → List Point → Point → Point → Bool
  adjacent a [] x y = false
  adjacent a (b ∷ bs) x y = C.or (pair a b x y) (adjacent b bs x y)
  flip : Evidence → Evidence
  flip (ev a b) = ev b a
  cycle : Point → Point → List Point → Evidence → Rel
  cycle p q rest e x y with same x y | C.and (G.has poly x) (G.has poly y)
    where poly = p ∷ q ∷ rest
  ... | false | true with adjacent p (q ∷ G.close rest p) x y
  ...   | true = e
  ...   | false = flip e
  cycle p q rest e x y | _ | _ = missing
  index : Point → List Point → Nat
  index x [] = zero
  index x (z ∷ zs) with same x z
  ... | true = zero
  ... | false = suc (index x zs)
  length : List Point → Nat
  length [] = zero
  length (_ ∷ xs) = suc (length xs)
  limit : Nat → Nat
  limit zero = zero
  limit (suc n) = n Agda.Builtin.Nat.+ limit n
  -- Fuel counts distinct pairs. The update uses the prohibited order of
  -- the target layer. It does not dispatch on the number of live sites.
  deliver : List Point → Rel → K.Table → Rel
  deliver xs r t x y with r x y
  ... | ev false false with same x y
  ...   | true = missing
  ...   | false = K.at t (index x xs) (index y xs)
  deliver xs r t x y | e = e
  fill : Nat → Point → List Point → Rel → Rel
  fill k p xs r = deliver xs r table where
    vs = K.range (length xs)
    raw = Lists.map (λ x → Lists.map (r x) xs) xs
    seeded = K.Pass.table vs raw (Law.Pass.partner k vs raw (index p xs))
    table = D.Iterate.go (Law.Pass.pass k vs) (D.zipEq (D.zipEq I.sameE)) (limit (length xs)) seeded
  marked : Point → Point → List Point → Bool
  marked p q xs = C.and (K.not (same p q)) (C.and (G.has xs p) (G.has xs q))
  restrict : List Point → Rel → Rel
  restrict xs r x y with C.and (G.has xs x) (G.has xs y)
  ... | true = r x y
  ... | false = missing

  segmentRel : Point → Point → Rel
  segmentRel x y a b = segmentBit (pair x y a b)

  polygonRest : Bool → Point → Point → List Point
  polygonRest hand p q = midpoint q far ∷ midpoint far near ∷ near ∷ [] where
    near = turn hand p q
    far = turn (K.not hand) q p
  polygonOn : Point → Point → List Point → List Point → Rel → Rel
  polygonOn p q rest zs r = fill 3 p zs (cycle p q rest (r p q))
  polygonRelation : Point → Point → List Point → Rel → Rel
  polygonRelation p q rest = polygonOn p q rest (p ∷ q ∷ rest)
  reflectedOn : Point → Point → List Point → List Point → Rel → Rel
  reflectedOn p q rest zs r = fill 4 p zs K₀.relation where
    module K₀ = R.Root same join mirror congruent parallel strip p q rest r
  reflectedRelation : Point → Point → List Point → Rel → Rel
  reflectedRelation p q rest = reflectedOn p q rest (unique (images (p ∷ q ∷ rest) (G.lines q (G.close rest p))))

  module Steps (origin tip : Point) (makeRest : Point → Point → List Point)
    (pentRel topRel : Point → Point → List Point → Rel → Rel) where
    polygonFrom : Point → Point → List Point → Rel → State
    polygonFrom p q rs r = state (arc p q) (p ∷ q ∷ rs) (pentRel p q rs r)
    reflectedState : Point → Point → List Point → Rel → State
    reflectedState p q rs r = state (arc p q) (unique (images (p ∷ q ∷ rs) (G.lines q (G.close rs p)))) (topRel p q rs r)
    up down : State → Maybe State
    up (state bare [] _) = just (state bare (origin ∷ []) blank)
    up (state bare (x ∷ []) _) with same x origin | same x tip
    ... | true | false = just (state (arc x tip) (x ∷ tip ∷ []) (segmentRel x tip))
    ... | _ | _ = nothing
    up (state bare _ _) = nothing
    up (state (arc p q) xs r) = selectUp (marked p q xs) (Lists.all (G.has (p ∷ q ∷ [])) xs) (read p q xs)
      (λ rest → Lists.all (G.has (p ∷ q ∷ rest)) xs) (polygonFrom p q (makeRest p q) r) (λ rest → reflectedState p q rest r)
    down (state bare (_ ∷ []) _) = just start
    down (state bare _ _) = nothing
    down (state (arc p q) xs r) with marked p q xs
    ... | false = nothing
    ... | true with Lists.all (G.has (p ∷ q ∷ [])) xs
    ...   | true = just (state bare (p ∷ []) blank)
    ...   | false with read p q xs
    ...     | nothing = nothing
    ...     | just rest with Lists.all (G.has (p ∷ q ∷ rest)) xs
    ...       | true = just (state (arc p q) (p ∷ q ∷ []) (restrict (p ∷ q ∷ []) r))
    ...       | false = just (state (arc p q) poly (restrict poly r)) where poly = p ∷ q ∷ rest
    bind : (State → Maybe State) → Maybe State → Maybe State
    bind _ nothing = nothing
    bind f (just s) = f s
    four : (State → Maybe State) → Maybe State → Maybe State
    four f s = bind f (bind f (bind f (bind f s)))
    tour : Maybe State → Maybe State
    tour s = four down (four up s)

  module Frame (origin tip : Point) (hand : Bool) = Steps origin tip (polygonRest hand) polygonRelation reflectedRelation
