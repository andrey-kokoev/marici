{-# OPTIONS --cubical --safe #-}
module UnorderedConeSupport where

open import Agda.Builtin.Equality
open import Agda.Builtin.Bool

-- A is retained. Supply U and a pair {B,V}, with A,U,B,V in
-- general position. The argument order below presents, but does not
-- order, the pair: the readout must be invariant under its swap.
module Build (Point Line : Set) (join : Point → Point → Line)
             (meet : Line → Line → Point)
             (swapJoin : (p q : Point) → join p q ≡ join q p) where
  hub : Point → Point → Point → Point → Point
  hub a u b v = meet (join a u) (join b v)
  swapHub : (a u b v : Point) → hub a u b v ≡ hub a u v b
  swapHub a u b v rewrite swapJoin b v = refl
  data Member (a u b v : Point) : Point → Set where
    root : Member a u b v a
    arm : Member a u b v u
    first : Member a u b v b
    second : Member a u b v v
    apex : Member a u b v (hub a u b v)
  swap : ∀ {a u b v p} → Member a u b v p → Member a u v b p
  swap root = root
  swap arm = arm
  swap first = second
  swap second = first
  swap {a} {u} {b} {v} apex rewrite swapHub a u b v = apex

-- Strict loss of information: an incidence symmetry fixes the input
-- but cannot fix an ordered frame. PG(2,2), coordinates from E.
import EmptyFrameObstruction as E
open E using (V; a; b; c; d; e; f; g; vec; dot; all; same; equal; and; Bottom)
-- (x,y,z) -> (x,y,z+y); dual (x,y,z) -> (x,y+z,z).
t dual : V → V
t a = a
t b = e
t c = c
t d = f
t e = b
t f = d
t g = g
dual a = a
dual b = b
dual c = e
dual d = d
dual e = c
dual f = g
dual g = f
symmetry : all (λ p → and (equal (vec (t (t p))) (vec p)) (and (equal (vec (dual (dual p))) (vec p)) (all λ l → same (dot (vec p) (vec l)) (dot (vec (t p)) (vec (dual l)))))) ≡ true
symmetry = refl
-- A=a,U=g; the pair is {b,e}; the intersection is c. Every fixed
-- point lies on the axis y=0 (line b), so not even a noncollinear
-- ordered triple can be recovered naturally from these data.
fixedOnAxis : (p : V) → t p ≡ p → dot (vec p) (vec b) ≡ false
fixedOnAxis a _ = refl
fixedOnAxis b ()
fixedOnAxis c _ = refl
fixedOnAxis d ()
fixedOnAxis e ()
fixedOnAxis f ()
fixedOnAxis g _ = refl
