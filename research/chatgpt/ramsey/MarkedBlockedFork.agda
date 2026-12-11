{-# OPTIONS --cubical --safe #-}
module MarkedBlockedFork where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality

-- Roles in a directed pentagon walk. A prime denotes the fresh twin.
data V : Set where a a′ b c c′ d d′ e e′ : V
data Role : Set where A B C D E : Role
role : V → Role
role a = A
role a′ = A
role b = B
role c = C
role c′ = C
role d = D
role d′ = D
role e = E
role e′ = E

data Color : Set where red blue absent : Color
between : Role → Role → Color
between A B = red
between B A = red
between B C = red
between C B = red
between C D = red
between D C = red
between D E = red
between E D = red
between E A = red
between A E = red
between _ _ = blue
edge : V → V → Color
edge a a = absent
edge a′ a′ = absent
edge b b = absent
edge c c = absent
edge c′ c′ = absent
edge d d = absent
edge d′ d′ = absent
edge e e = absent
edge e′ e′ = absent
edge a a′ = red
edge a′ a = red
edge c c′ = red
edge c′ c = red
edge x y = between (role x) (role y)

-- Explicit opposite faces blocking every twin; no witness search.
record Pair : Set where
  constructor pair
  field x y : V
open Pair
r bl : V → Pair
r a = pair a′ b
r a′ = pair a b
r b = pair a a′
r c = pair c′ b
r c′ = pair c b
r d = pair c c′
r d′ = pair c c′
r e = pair a a′
r e′ = pair a a′
bl a = pair d d′
bl a′ = pair d d′
bl b = pair d d′
bl c = pair e e′
bl c′ = pair e e′
bl d = pair d′ a
bl d′ = pair d a
bl e = pair e′ c
bl e′ = pair e c

_and_ : Bool → Bool → Bool
true and v = v
false and _ = false
infixr 4 _and_
all : (V → Bool) → Bool
all f = f a and f a′ and f b and f c and f c′ and f d and f d′ and f e and f e′
is : Color → Color → Bool
is red red = true
is blue blue = true
is _ _ = false
face : Color → V → Pair → Bool
face k v t = is k (edge v (x t)) and is k (edge v (y t)) and is k (edge (x t) (y t))
blocked : all (λ v → face red v (r v) and face blue v (bl v)) ≡ true
blocked = refl

-- The constructor uses retained roles, not the checker.
link : V → Color
link d = red
link c = blue
link v = edge d v
not : Bool → Bool
not true = false
not false = true
safeLink : Color → Bool
safeLink k = all λ u → all λ v → all λ w → not
  (is k (link u) and is k (link v) and is k (link w) and face k u (pair v w))
sourceSafe : Color → Bool
sourceSafe k = all λ t → all λ u → all λ v → all λ w → not
  (is k (edge t u) and is k (edge t v) and is k (edge t w) and face k u (pair v w))
verified : (sourceSafe red and sourceSafe blue and safeLink red and safeLink blue) ≡ true
verified = refl
