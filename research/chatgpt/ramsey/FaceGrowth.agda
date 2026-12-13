{-# OPTIONS --cubical --safe #-}
module FaceGrowth where

open import Forecast
open import Continuation using (module PartnerTest)
open Both

-- A mask uses Y for a free coordinate and N for a fixed coordinate.
Allows : Color → Color → Color → Set
Allows Y b a = Unit
Allows N b a = same b a

Inside : ∀ {n} → Row n → Row n → Row n → Set
Inside z m y = ∀ i → Allows (m i) (z i) (y i)

Face : ∀ {n} → Rule → Graph n → Row n → Row n → Set
Face r g z m = ∀ y → Inside z m y → Pass r g y

shrink : ∀ {n} {r} {g : Graph n} {z m u} →
  (∀ i → same Y (u i) → same Y (m i)) → Face r g z m → Face r g z u
shrink {z = z} {m} {u} sub face y inside = face y λ i →
  weaken (u i) (m i) (z i) (y i) (sub i) (inside i) where
  weaken : ∀ a b w v → (same Y a → same Y b) → Allows a w v → Allows b w v
  weaken _ Y _ _ _ _ = unit
  weaken N N _ _ _ p = p
  weaken Y N _ _ f _ with f unit
  ... | ()

fill : Color → Color → Color → Color
fill c Y b = c
fill c N b = b

corner : ∀ {n} → Color → Row n → Row n → Row n
corner c z m i = fill c (m i) (z i)

member : ∀ c a b → Allows a b (fill c a b)
member c Y b = unit
member c N Y = unit
member c N N = unit

largest : ∀ c a b v → Allows a b v → same c v → same c (fill c a b)
largest Y Y _ _ _ _ = unit
largest N Y _ _ _ _ = unit
largest c N Y Y _ p = p
largest c N N N _ p = p
largest c N Y N ()
largest c N N Y ()

-- Fix a legal parent and a passing x for the interpretation as growth.
-- The implications about Pass itself need neither hypothesis.
module Growth {n} (r : Rule) (g : Graph n) (x z m : Row n) (b a : Color) where
  open Update r g x using (put; tail)
  open PartnerTest r g x using (Shared; unpack; smaller; fullPass)

  ChildFace = Face r (add g x) (put b z) (put a m)
  Clear = ∀ c → Allows a b c → Not (Shared c (corner c z m))

  restrict : ChildFace → Face r g z m
  restrict child y inside = fst (unpack (put b y) (child (put b y) fit)) where
    center : ∀ d k → Allows d k k
    center Y _ = unit
    center N Y = unit
    center N N = unit
    fit : Inside (put b z) (put a m) (put b y)
    fit apex = center a b
    fit (old i) = inside i

  required : ChildFace → Clear
  required child c allowed = snd (unpack w (child w fit)) where
    w = put c (corner c z m)
    fit : Inside (put b z) (put a m) w
    fit apex = allowed
    fit (old i) = member c (m i) (z i)

  sufficient : Face r g z m → Clear → ChildFace
  sufficient parent clear w fit = fullPass w
    (smaller c (corner c z m) (tail w)
      (λ i → largest c (m i) (z i) (w (old i)) (fit (old i)))
      (parent (tail w) (λ i → fit (old i)))
      (both (parent (corner c z m) (λ i → member c (m i) (z i)))
            (clear c (fit apex)))) where
    c = w apex

  -- On an old face, a shared clique at an allowed corner witnesses loss.
  lost : ∀ c → Allows a b c → Shared c (corner c z m) → Not ChildFace
  lost c ok q child = required child c ok q
