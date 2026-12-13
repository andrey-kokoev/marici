{-# OPTIONS --cubical --safe #-}
module ReverseConstruction where

open import Forecast using (Shape; Rule; Graph; Legal; Not)
open import ConstructionMemory using (module History)

-- Index only admissible designs. The family can fix rows or contacts,
-- but every remaining design must pass on every reference parent.
module Design (r : Rule) (n m : Shape) (P D : Set)
  (run : P → History.Run r n m) (left right : D → Graph n)
  (legalL : ∀ p d → Legal r (History.result r n (run p) (left d)))
  (legalR : ∀ p d → Legal r (History.result r n (run p) (right d))) where
  open History r n

  Loss : P → D → Set
  Loss p d = Kernel (run p) (left d) (right d)

  direct : ∀ p d → Loss p d → Merge (left d) (right d)
  direct p d = via (run p) (legalL p d) (legalR p d)

  Fits : (D → Set) → P → Set
  Fits R p = ∀ d → R d → Not (Loss p d)

  Keeps : (P → Set) → D → Set
  Keeps A d = ∀ p → A p → Not (Loss p d)

  forward : ∀ R A → (∀ p → A p → Fits R p) → ∀ d → R d → Keeps A d
  forward R A f d rd p ap = f p ap d rd

  backward : ∀ R A → (∀ d → R d → Keeps A d) → ∀ p → A p → Fits R p
  backward R A f p ap d rd = f d rd p ap

  -- Closing the brief changes no design, hence no forced contact.
  close : ∀ R p → Fits R p → Fits (Keeps (Fits R)) p
  close R p f d k = k p f

  reopen : ∀ R p → Fits (Keeps (Fits R)) p → Fits R p
  reopen R p f d rd = f d (λ q g → g d rd)

  -- E describes the alternatives to exclude. Use the same type for
  -- a wrong contact, a wrong relation, or all designs except one.
  Excludes : (D → Set) → (P → Set) → Set
  Excludes R E = ∀ p → E p → Not (Fits R p)

  data Hit (R : D → Set) (p : P) : Set where
    lost : ∀ d → R d → Loss p d → Hit R p

  cover : ∀ R E → (∀ p → E p → Hit R p) → Excludes R E
  cover R E h p e f with h p e
  ... | lost d rd l = f d rd l

  data Check (R : D → Set) (p : P) : Set where
    pass : Fits R p → Check R p
    fail : Hit R p → Check R p

  uncover : ∀ R E → (∀ p → Check R p) → Excludes R E → ∀ p → E p → Hit R p
  uncover R E decide ex p e with decide p
  ... | fail h = h
  ... | pass f with ex p e f
  ...   | ()
