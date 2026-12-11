{-# OPTIONS --cubical --safe #-}
module PairForwardSeed where

open import Agda.Builtin.Bool
open import Agda.Builtin.Cubical.Path using (_≡_)
open import PentagonForwardMark using (Walk; walk; forward)

-- Base convention: two generated endpoints and a directed first-sign edge.
data End : Set where left right : End
other : End → End
other left = right
other right = left
same : End → End → Bool
same left left = true
same right right = true
same _ _ = false

data Vertex : Set where
  old arm : End → Vertex
  hub : Vertex

-- Keep the base edge. Give each endpoint its own arm. Link the hub to
-- both arms. All other distinct pairs have the second sign.
edge : Vertex → Vertex → Bool
edge (old i) (old j) = same (other i) j
edge (old i) (arm j) = same i j
edge (arm i) (old j) = same i j
edge (arm _) hub = true
edge hub (arm _) = true
edge _ _ = false

-- Follow the old edge and return by the new arms. No cycle witness input.
seed : End → Walk Vertex
seed i = walk (old i) (old (other i)) (arm (other i)) hub (arm i)
output = forward (seed left)

-- Exhaustive specification: encode every generated vertex by its position
-- in the derived walk, with an inverse. Test the complete adjacency law.
data Pos : Set where p0 p1 p2 p3 p4 : Pos
at : Pos → Vertex
at p0 = Walk.root (seed left)
at p1 = Walk.tip (seed left)
at p2 = Walk.after (seed left)
at p3 = Walk.opposite (seed left)
at p4 = Walk.before (seed left)
position : Vertex → Pos
position (old left) = p0
position (old right) = p1
position (arm right) = p2
position hub = p3
position (arm left) = p4
covers : (x : Vertex) → at (position x) ≡ x
covers (old left) _ = old left
covers (old right) _ = old right
covers (arm right) _ = arm right
covers hub _ = hub
covers (arm left) _ = arm left
unique : (i : Pos) → position (at i) ≡ i
unique p0 _ = p0
unique p1 _ = p1
unique p2 _ = p2
unique p3 _ = p3
unique p4 _ = p4
next : Pos → Pos
next p0 = p1
next p1 = p2
next p2 = p3
next p3 = p4
next p4 = p0
eq : Pos → Pos → Bool
eq p0 p0 = true
eq p1 p1 = true
eq p2 p2 = true
eq p3 p3 = true
eq p4 p4 = true
eq _ _ = false
or and : Bool → Bool → Bool
or true _ = true
or false b = b
and true b = b
and false _ = false
all : (Pos → Bool) → Bool
all f = and (f p0) (and (f p1) (and (f p2) (and (f p3) (f p4))))
iff : Bool → Bool → Bool
iff true b = b
iff false true = false
iff false false = true
cycle : all (λ i → all (λ j → iff (edge (at i) (at j)) (or (eq (next i) j) (eq (next j) i)))) ≡ true
cycle _ = true

tripleOK : Pos → Pos → Pos → Bool
tripleOK i j k with or (eq i j) (or (eq j k) (eq k i))
... | true = true
... | false = iff false (and (iff a b) (iff b c)) where
  a = edge (at i) (at j)
  b = edge (at j) (at k)
  c = edge (at k) (at i)
legal33 : all (λ i → all (λ j → all (tripleOK i j))) ≡ true
legal33 _ = true
