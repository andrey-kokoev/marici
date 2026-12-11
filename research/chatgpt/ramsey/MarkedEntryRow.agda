{-# OPTIONS --cubical --safe #-}
module MarkedEntryRow where

open import Agda.Builtin.Bool
open import Agda.Builtin.Nat using (Nat; zero; suc; _<_; _==_; _+_)
open import Agda.Builtin.List using (List; []; _∷_)
open import Agda.Builtin.Cubical.Path using (_≡_)
open import MarkedChain using (Rows; diagonal; spoke; bit; row; desc; length; free; same; _and_; _++_; stage)
import MarkedSquareFork as F
import MarkedSquareHandoff as H

not : Bool → Bool
not true = false
not false = true

filter : (Nat → Bool) → Rows → Rows
filter p [] = []
filter p (x ∷ xs) with p x
... | true = x ∷ filter p xs
... | false = filter p xs

any : (Nat → Bool) → Rows → Bool
any p [] = false
any p (x ∷ xs) with p x
... | true = true
... | false = any p xs

edge : Rows → Nat → Nat → Bool
edge g x y with x < y
... | true = bit (row g y) x
... | false = bit (row g x) y

-- Decode the common square in the two source presentations.
mark : Nat → H.LayerName
mark 0 = H.onSquare (F.corner F.a)
mark 1 = H.onSquare (F.spoke F.a)
mark 2 = H.onSquare (F.corner F.c)
mark 3 = H.onSquare (F.corner F.b)
mark 4 = H.onSquare (F.spoke F.c)
mark 5 = H.onSquare (F.spoke F.d)
mark 6 = H.onSquare (F.corner F.d)
mark 7 = H.onSquare (F.spoke F.b)
mark _ = H.later

module Entry (g : Rows) (layer : Nat → H.LayerName) (inc : F.Increment) where
  V = desc (length g)
  D : Bool
  D = sign inc where
    sign : F.Increment → Bool
    sign F.first = true
    sign F.second = false
  -- Number of other vertices in an opposite-sign obligation containing v.
  k : Nat
  k = size inc where
    size : F.Increment → Nat
    size F.first = 3
    size F.second = 2
  inS inT laterV : Nat → Bool
  inS x with layer x
  ... | H.seed = true
  ... | _ = false
  inT x with layer x
  ... | H.eightOnly = true
  ... | _ = false
  laterV x with layer x
  ... | H.later = true
  ... | _ = false
  link : Nat → Nat → Bool
  link x y = not (x == y) and same D (edge g x y)
  unit : Nat → (Nat → Bool) → Bool
  unit v allowed = not (free g (not D) k (filter (λ w → allowed w and same (not D) (edge g v w)) V))
  square : Nat → Rows → Bool
  square v (t ∷ []) = any (λ a → link v a and (not (link t a) and any (λ b → link t b and (not (link v b) and link a b)) S)) S
    where S = filter inS V
  square _ _ = false
  contactD : Nat → Bool
  contactD v with layer v
  ... | H.seed = unit v (λ w → not (inS w))
  ... | H.eightOnly = unit v laterV
  ... | H.later = square v (filter (λ t → inT t and link v t) V)
  encode : Nat → Nat
  encode zero = 0
  encode (suc n) with same D (contactD n)
  ... | true = encode n + pow n where
    pow : Nat → Nat
    pow zero = 1
    pow (suc j) = pow j + pow j
  ... | false = encode n
  result = g ++ (encode (length g) ∷ [])

from44 : stage 18 4 5 (Entry.result diagonal mark F.second) ≡ true
from44 _ = true
from35 : stage 14 4 5 (Entry.result spoke mark F.first) ≡ true
from35 _ = true
