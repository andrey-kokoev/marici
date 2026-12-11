{-# OPTIONS --cubical --safe #-}
module LiveGraphIsoChecks where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.Maybe
open import Agda.Builtin.List
open import LiveGraphIso

data Hit {A : Set} : Maybe A → Set where
  yes : ∀ {a} → Hit (just a)
bo : ∀ {a b} → a ≡ b → Hit (bool a b)
bo {true} refl = yes
bo {false} refl = yes
fl : ∀ {a b} → a ≡ b → Hit (flags a b)
fl {bare} refl = yes
fl {arc true true} refl = yes
fl {arc true false} refl = yes
fl {arc false true} refl = yes
fl {arc false false} refl = yes
sl : ∀ {A} {xs : List A} {a b : Slot xs} → a ≡ b → Hit (slots a b)
sl {a = here} refl = yes
sl {a = there i} refl with slots i i | sl {a = i} refl
... | just _ | yes = yes
allOK : ∀ {A} {xs : List A} {P : Slot xs → Set} (d : (i : Slot xs) → Maybe (P i)) → (∀ i → Hit (d i)) → Hit (all d)
allOK {xs = []} d ok = yes
allOK {xs = x ∷ xs} d ok with d here | ok here | all (λ j → d (there j)) | allOK (λ j → d (there j)) (λ j → ok (there j))
... | just _ | yes | just _ | yes = yes
verified : ∀ {g h} (w : Iso g h) → Hit (verify g h (Iso.f w) (Iso.inv w))
verified {g} {h} w with bool (kind g) (kind h) | bo (Iso.markKind w)
  | all dl | allOK dl (λ i → sl (Iso.left w i)) | all dr | allOK dr (λ j → sl (Iso.right w j))
  | all dm | allOK dm (λ i → fl (Iso.marks w i)) | all de | allOK de (λ i → allOK _ (λ j → bo (Iso.edges w i j))) where
  dl = λ i → slots (Iso.inv w (Iso.f w i)) i
  dr = λ j → slots (Iso.f w (Iso.inv w j)) j
  dm = λ i → flags (flag g i) (flag h (Iso.f w i))
  de = λ i → all (λ j → bool (sign g i j) (sign h (Iso.f w i) (Iso.f w j)))
... | just _ | yes | just _ | yes | just _ | yes | just _ | yes | just _ | yes = yes
