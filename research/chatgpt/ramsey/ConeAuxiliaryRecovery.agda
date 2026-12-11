{-# OPTIONS --cubical --safe #-}
module ConeAuxiliaryRecovery where

open import Agda.Builtin.Cubical.Path using (_≡_)

-- Incidence formulation with partial joins and meets: a construction
-- has to establish uniqueness, not assign a value to a degenerate cross.
module Recovery (Point Line : Set) (On : Point → Line → Set) where
  record Join (a b : Point) (l : Line) : Set where
    field first : On a l
          second : On b l
          unique : (m : Line) → On a m → On b m → m ≡ l
  record Meet (l m : Line) (q : Point) : Set where
    field first : On q l
          second : On q m
          unique : (p : Point) → On p l → On p m → p ≡ q

  -- A,B,H,U,V are the named output points. In the forward cone
  -- BU lies on BQ and AV on AQ. Those last two lines meet at Q.
  recover : {a b u v q : Point} {bq aq bu av : Line} {r : Point}
          → Join b u bu → Join a v av → Meet bu av r
          → On b bq → On u bq → On a aq → On v aq → Meet bq aq q
          → r ≡ q
  recover {bq = bq} {aq = aq} {r = r} j k m bOn uOn aOn vOn target =
    Meet.unique target r
      (along (Join.unique j bq bOn uOn) (Meet.first m))
      (along (Join.unique k aq aOn vOn) (Meet.second m)) where
    open import Agda.Primitive.Cubical using (primINeg; primTransp; i0)
    along : ∀ {l n} → l ≡ n → On r n → On r l
    along path x = primTransp (λ i → On r (path (primINeg i))) i0 x
