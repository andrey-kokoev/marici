{-# OPTIONS --cubical --safe #-}
module FlagAlignmentComplete where

open import Agda.Builtin.Equality
import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import LiveGraphIso
open import LiveGraphIsoChecks
open import FlagAlignment
import BlindMarkedJourney as J
import IsolatedGraphMove as M

sym : ∀ {A : Set} {x y : A} → x ≡ y → y ≡ x
sym refl = refl
_∙_ : ∀ {A : Set} {x y z : A} → x ≡ y → y ≡ z → x ≡ z
refl ∙ q = q
infixr 3 _∙_
Unique : (g : Graph) → Set
Unique g = ∀ i j → flag g i ≡ flag g j → i ≡ j
carry : ∀ {g h} → Iso g h → Unique h → Unique g
carry w u i j p = sym (Iso.left w i) ∙ cong (Iso.inv w) (u _ _ (sym (Iso.marks w i) ∙ p ∙ Iso.marks w j)) ∙ Iso.left w j
inj : ∀ {A : Set} {x : A} {xs : List A} {j i : Slot xs} → there {x = x} j ≡ there i → j ≡ i
inj refl = refl
seekOK : ∀ {A} (xs : List A) (l : Slot xs → Flag) k (t : Slot xs) → k ≡ l t → (∀ j → k ≡ l j → j ≡ t) → seek xs l k ≡ just t
seekOK (_ ∷ xs) l k t hit unique with flags k (l here) in test
... | just p = cong just (unique here p)
... | nothing = next t hit unique where
  next : ∀ t → k ≡ l t → (∀ j → k ≡ l j → j ≡ t) → map there (seek xs (λ i → l (there i)) k) ≡ just t
  next here h _ = clash (fl h) test where
    clash : ∀ {A B : Set} {m : Maybe A} → Hit m → m ≡ nothing → B
    clash yes ()
  next (there i) h u rewrite seekOK xs (λ j → l (there j)) k i h (λ j p → inj (u (there j) p)) = refl

record Got {A : Set} {xs : List A} {B : Set} (d : Slot xs → Maybe B) (f : Slot xs → B) (m : Maybe (Slot xs → B)) : Set where
  field built : Slot xs → B
        result : m ≡ just built
        agrees : ∀ i → built i ≡ f i
collect : ∀ {A B : Set} (xs : List A) (d : Slot xs → Maybe B) f → (∀ i → d i ≡ just (f i)) → Got d f (all d)
collect [] _ _ _ = record { built = λ () ; result = refl ; agrees = λ () }
collect (_ ∷ xs) d f p with d here | p here | all (λ i → d (there i)) | collect xs (λ i → d (there i)) (λ i → f (there i)) (λ i → p (there i))
... | just ._ | refl | just ._ | record { result = refl ; agrees = q } = record { built = _ ; result = refl ; agrees = λ { here → refl ; (there j) → q j } }

module By {g h} (w : Iso g h) (s : Pos g → Flag) (t : Pos h → Flag) (colors : ∀ i → s i ≡ t (Iso.f w i)) (ug : ∀ i j → s i ≡ s j → i ≡ j) where
  v = M.reverseIso w
  back : ∀ j → t j ≡ s (Iso.inv w j)
  back j = sym (cong t (Iso.right w j)) ∙ sym (colors (Iso.inv w j))
  uh : ∀ i j → t i ≡ t j → i ≡ j
  uh i j p = sym (Iso.right w i) ∙ cong (Iso.f w) (ug _ _ (sym (back i) ∙ p ∙ back j)) ∙ Iso.right w j
  F = collect _ _ _ (λ i → seekOK _ t (s i) _ (colors i) (λ j p → uh j _ (sym p ∙ colors i)))
  G = collect _ _ _ (λ i → seekOK _ s (t i) _ (back i) (λ j p → ug j _ (sym p ∙ back i)))
  f = Got.built F
  inv = Got.built G
  ef = Got.agrees F
  ei = Got.agrees G
  cert : Iso g h
  cert = record { f = f ; inv = inv ; left = λ i → ei (f i) ∙ cong (Iso.inv w) (ef i) ∙ Iso.left w i
    ; right = λ j → ef (inv j) ∙ cong (Iso.f w) (ei j) ∙ Iso.right w j ; markKind = Iso.markKind w
    ; marks = λ i → Iso.marks w i ∙ cong (flag h) (sym (ef i))
    ; edges = λ i j → Iso.edges w i j ∙ cong (λ x → sign h x (Iso.f w j)) (sym (ef i)) ∙ cong (sign h (f i)) (sym (ef j)) }
  aligned : Hit (by g h s t)
  aligned rewrite Got.result F | Got.result G = verified cert
module Align {g h} (w : Iso g h) (ug : Unique g) where
  aligned = By.aligned w (flag g) (flag h) (Iso.marks w) ug
  matches : J.match g h ≡ Agda.Builtin.Bool.true
  matches with try g h (zipSlot (Graph.sites h)) (zipSlot (Graph.sites g))
  ... | just _ = refl
  ... | nothing with J.orderedMatch g h
  ...   | just _ = refl
  ...   | nothing with align g h | aligned
  ...     | just _ | yes = refl
colorMatch : ∀ g h → Hit (by g h (color g) (color h)) → J.match g h ≡ Agda.Builtin.Bool.true
colorMatch g h hit with try g h (zipSlot (Graph.sites h)) (zipSlot (Graph.sites g))
... | just _ = refl
... | nothing with J.orderedMatch g h
...   | just _ = refl
...   | nothing with align g h
...     | just _ = refl
...     | nothing with by g h (color g) (color h) | hit
...       | just _ | yes = refl
