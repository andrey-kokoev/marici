{-# OPTIONS --cubical --safe #-}
module ContactExchange where

open import Contact using (Color; Y; N; Not; _≡_; refl)

-- States may be the members of any signed recovery class.
module Dependence (State Index : Set) (read : State → Index → Color) where
  Agree : (Index → Set) → State → State → Set
  Agree I h k = ∀ i → I i → read h i ≡ read k i

  Cl : (Index → Set) → Index → Set
  Cl I x = ∀ h k → Agree I h k → read h x ≡ read k x

  extensive : ∀ I x → I x → Cl I x
  extensive I x p h k a = a x p
  monotone : ∀ I J → (∀ i → I i → J i) → ∀ x → Cl I x → Cl J x
  monotone I J sub x f h k a = f h k (λ i p → a i (sub i p))
  flatten : ∀ I x → Cl (Cl I) x → Cl I x
  flatten I x f h k a = f h k (λ i p → p h k a)

  After : (Index → Set) → Index → Index → Set
  After I x y = ∀ h k → Agree I h k → read h x ≡ read k x → read h y ≡ read k y
  Exchange : Set₁
  Exchange = ∀ I x y → Not (Cl I y) → After I x y → After I y x

  Apart : State → State → Index → Set
  Apart h k i = Not (read h i ≡ read k i)
  SupportIn : (Index → Set) → Index → Index → Set
  SupportIn I y x = ∀ h k → Agree I h k → Apart h k y → Apart h k x

  forward : ∀ I x y → After I x y → SupportIn I y x
  forward I x y f h k a dy ex = dy (f h k a ex)
  stable : ∀ (p q : Color) → Not (Not (p ≡ q)) → p ≡ q
  stable Y Y _ = refl
  stable N N _ = refl
  stable Y N f with f (λ ())
  ... | ()
  stable N Y f with f (λ ())
  ... | ()
  backward : ∀ I x y → SupportIn I y x → After I x y
  backward I x y f h k a ex = stable (read h y) (read k y) (λ dy → f h k a dy ex)

  NoStrict : Set₁
  NoStrict = ∀ I x y → Not (Cl I y) → SupportIn I y x → SupportIn I x y
  criterion : Exchange → NoStrict
  criterion e I x y v sub = forward I y x (e I x y v (backward I x y sub))
  converse : NoStrict → Exchange
  converse f I x y v dep = backward I y x (f I x y v (forward I x y dep))
