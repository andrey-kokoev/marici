{-# OPTIONS --cubical --safe #-}
module AbstractMarkedEdgeFlip where

open import AbstractConeExtension

data Mark : Set where p q : Mark
data V (X : Set) : Set where mark : Mark → V X; base : X → V X

triangle = step (step (step end))

-- e = p for red, q for blue. Background edges always copy p.
module Color {X : Set} (R : V X → V X → Set) (e : Mark)
  (sym : ∀ a b → R a b → R b a) (irr : ∀ a → R a a → Void) where
  data Link : V X → Set where
    special : Link (mark e)
    copied : ∀ {x} → R (mark p) (base x) → Link (base x)
  module I = Insert R Link
  Clear = ∀ x y → R (mark p) (base x) → R (mark p) (base y) →
    R (mark e) (base x) → R (mark e) (base y) → R (base x) (base y) → Void
  OldSafe = Not (Clique (step triangle) (λ _ → Unit) R)
  NewSafe = Not (Clique (step triangle) (λ _ → Unit) I.Edge)
  safe : OldSafe → Clear → NewSafe
  safe oldSafe clear = I.safe triangle oldSafe face where
    check : ∀ {a b c} → Link a → Link b → Link c → R a b → R a c → R b c → Void
    check special special _ ab _ _ = irr _ ab
    check special _ special _ ac _ = irr _ ac
    check _ special special _ _ bc = irr _ bc
    check special (copied bx) (copied cx) ab ac bc = clear _ _ bx cx ab ac bc
    check (copied ax) special (copied cx) ab ac bc = clear _ _ ax cx (sym _ _ ab) bc ac
    check (copied ax) (copied bx) special ab ac bc = clear _ _ ax bx (sym _ _ ac) (sym _ _ bc) ab
    check (copied ax) (copied bx) (copied cx) ab ac bc = oldSafe
      (pick _ (both unit (pick _ (both (both unit ax) (pick _ (both (both (both unit bx) ab)
        (pick _ (both (both (both (both unit cx) ac) bc) unit))))))))
    face : Not (Clique triangle Link R)
    face (pick a (both la (pick b (both (both lb ab) (pick c (both (both (both lc ac) bc) _)))))) = check la lb lc ab ac bc

  necessary : NewSafe → Clear
  necessary ok x y px py ex ey xy = ok (pick apex (both unit
    (pick (old (mark e)) (both (both unit special)
    (pick (old (base x)) (both (both (both unit (copied px)) ex)
    (pick (old (base y)) (both (both (both (both unit (copied py)) ey) xy) unit))))))))
