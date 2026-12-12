{-# OPTIONS --safe --cubical #-}
module PGALocalUniformContactLimit where

-- Necessary condition only. No part of this test selects or writes a site.
open import Agda.Builtin.Bool
open import Agda.Builtin.Equality

-- With a complete symmetric two-color relation, encode a color by true
-- if it equals the old edge color. If a new site treats the endpoints
-- alike, it must send false to both or complete a true triangle.
-- If all three do this, any false internal edge makes a false triangle
-- with the first endpoint. Otherwise the three make a true triangle.
mono : Bool → Bool → Bool → Bool
mono true true true = true
mono false false false = true
mono _ _ _ = false

-- Return a monochromatic triangle among the five named vertices.
-- Inputs u,v,w: common contacts to the two endpoints for each new site.
-- Inputs ij,jk,ki: the edges inside the new triple, in that order.
data Witness (u v w ij jk ki : Bool) : Set where
  atI : mono true u u ≡ true → Witness u v w ij jk ki
  atJ : mono true v v ≡ true → Witness u v w ij jk ki
  atK : mono true w w ≡ true → Witness u v w ij jk ki
  atIJ : mono u v ij ≡ true → Witness u v w ij jk ki
  atJK : mono v w jk ≡ true → Witness u v w ij jk ki
  atKI : mono w u ki ≡ true → Witness u v w ij jk ki
  inside : mono ij jk ki ≡ true → Witness u v w ij jk ki
limit : ∀ u v w ij jk ki → Witness u v w ij jk ki
limit true _ _ _ _ _ = atI refl
limit false true _ _ _ _ = atJ refl
limit false false true _ _ _ = atK refl
limit false false false false _ _ = atIJ refl
limit false false false true false _ = atJK refl
limit false false false true true false = atKI refl
limit false false false true true true = inside refl
