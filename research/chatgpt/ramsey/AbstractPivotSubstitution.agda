{-# OPTIONS --cubical --safe #-}
module AbstractPivotSubstitution where

open import AbstractConeExtension using (Add; apex; old; Void; Not)

data Sum (X Y : Set) : Set where out : X → Sum X Y; inside : Y → Sum X Y

-- Work at either color. R and S denote the symmetric, loopless edge
-- relations of that color in the marked source and replacement graphs.
module Replace {X Y : Set} (R : Add X → Add X → Set) (S : Y → Y → Set)
  (noR : ∀ {a b c} → R a b → R a c → R b c → Void)
  (noS : ∀ {a b c} → S a b → S a c → S b c → Void) where
  Edge : Sum X Y → Sum X Y → Set
  Edge (out a) (out b) = R (old a) (old b)
  Edge (out a) (inside _) = R apex (old a)
  Edge (inside _) (out b) = R apex (old b)
  Edge (inside a) (inside b) = S a b

  -- Converse for this architecture: an old neighbor closes every
  -- internal triangle of its color into a tetrahedron.
  necessary : (x : X) → R apex (old x) →
    ((a b c d : Sum X Y) → Edge a b → Edge a c → Edge a d → Edge b c → Edge b d → Edge c d → Void) →
    ∀ a b c → S a b → S a c → S b c → Void
  necessary x link forbid a b c ab ac bc = forbid (out x) (inside a) (inside b) (inside c) link link link ab ac bc

  safe : (a b c d : Sum X Y) → Edge a b → Edge a c → Edge a d → Edge b c → Edge b d → Edge c d → Void
  safe (out a) (out b) (out c) d ab ac ad bc bd cd = noR ab ac bc
  safe (out a) (out b) (inside c) d ab ac ad bc bd cd = noR ac bc ab
  safe (out a) (inside b) (out c) d ab ac ad bc bd cd = noR ab bc ac
  safe (inside a) (out b) (out c) d ab ac ad bc bd cd = noR ab ac bc
  safe (out a) (inside b) (inside c) (out d) ab ac ad bc bd cd = noR ab bd ad
  safe (inside a) (out b) (inside c) (out d) ab ac ad bc bd cd = noR ab ad bd
  safe (inside a) (inside b) (out c) (out d) ab ac ad bc bd cd = noR ac ad cd
  safe (out a) (inside b) (inside c) (inside d) ab ac ad bc bd cd = noS bc bd cd
  safe (inside a) (out b) (inside c) (inside d) ab ac ad bc bd cd = noS ac ad cd
  safe (inside a) (inside b) (out c) (inside d) ab ac ad bc bd cd = noS ab ad bd
  safe (inside a) (inside b) (inside c) d ab ac ad bc bd cd = noS ab ac bc
