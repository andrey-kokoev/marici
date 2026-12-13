{-# OPTIONS --cubical --safe #-}
module ProfileProbes where
open import ContactDuality using (Both; both; Pick; pick; Choice; first; second; Not)
open import Agda.Builtin.Bool using (Bool; true; false)
open import Agda.Builtin.Equality using (_≡_; refl)

data Different : Bool → Bool → Set where
  yes-no : Different true false
  no-yes : Different false true

apart : ∀ {x y} → Different x y → Not (x ≡ y)
apart yes-no ()
apart no-yes ()

-- The same step applies to repairs, complementary demands and probes.
module Cover (Requirement Action : Set) (hits : Action → Requirement → Set)
             (dec : ∀ a r → Choice (hits a r) (Not (hits a r))) where
  Active = Requirement → Set
  Family = Action → Set
  Meets : Active → Family → Set
  Meets U S = ∀ r → U r → Pick Action (λ a → Both (S a) (hits a r))
  After : Active → Action → Active
  After U a r = Both (U r) (Not (hits a r))
  Insert : Action → Family → Family
  Insert a S b = Choice (b ≡ a) (S b)

  project : ∀ U a S → Meets U (Insert a S) → Meets (After U a) S
  project U a S cover r (both u no) with cover r u
  ... | pick b (both (second s) h) = pick b (both s h)
  ... | pick .a (both (first refl) h) with no h
  ...   | ()

  realize : ∀ U a S → Meets (After U a) S → Meets U (Insert a S)
  realize U a S cover r u with dec a r
  ... | first h = pick a (both (first refl) h)
  ... | second no with cover r (both u no)
  ...   | pick b (both s h) = pick b (both (second s) h)

  -- Branch only on actions that meet one chosen outstanding requirement.
  branch : ∀ U S r → U r → Meets U S →
           Pick Action (λ a → Both (S a) (Both (hits a r) (Meets (After U a) S)))
  branch U S r u ok with ok r u
  ... | pick a (both s h) = pick a (both s (both h (λ t z → ok t (Both.fst z))))

module Observations (Row Probe : Set) (answer : Probe → Row → Bool) where
  Pair = Both Row Row
  separates : Probe → Pair → Set
  separates p (both x y) = Different (answer p x) (answer p y)
  decide : ∀ p xy → Choice (separates p xy) (Not (separates p xy))
  decide p (both x y) with answer p x | answer p y
  ... | true | false = first yes-no
  ... | false | true = first no-yes
  ... | true | true = second (λ ())
  ... | false | false = second (λ ())
  module Step = Cover Pair Probe separates decide

  same-block : ∀ p x y → Not (separates p (both x y)) → answer p x ≡ answer p y
  same-block p x y no with answer p x | answer p y
  ... | true | true = refl
  ... | false | false = refl
  ... | true | false with no yes-no
  ...   | ()
  same-block p x y no | false | true with no no-yes
  ...   | ()

  remains : ∀ p x y → answer p x ≡ answer p y → Not (separates p (both x y))
  remains p x y eq hit = apart hit eq
