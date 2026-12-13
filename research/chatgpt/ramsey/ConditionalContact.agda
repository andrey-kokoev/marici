{-# OPTIONS --cubical --safe #-}
module ConditionalContact where

open import Forecast using (Color; Y; N; Void; Not; Both; both; Graph; Row; Rule; Future; add; next; step)
open Both

-- A table cell contains evidence of a realization. The context and the
-- two chosen contacts are fixed before we form the four cells.
module Cell (P : Color → Color → Set) where
  Functional : Set
  Functional = ∀ i → P i N → P i Y → Void
  Block : Set
  Block = Both (P N N) (P Y N)
  High : Set
  High = Both (P N Y) (P Y Y)
  Copy : Set
  Copy = Both (P N N) (P Y Y)
  Invert : Set
  Invert = Both (P N Y) (P Y N)

  data Varies : Set where
    up : Copy → Varies
    down : Invert → Varies
  data Lost : Set where
    low : Block → Lost
    high : High → Lost
  data Output (i : Color) : Set where
    zeroBit : P i N → Output i
    oneBit : P i Y → Output i
  data Mode : Set where
    active : Varies → Mode
    inactive : Lost → Mode

  classify : Output N → Output Y → Mode
  classify (zeroBit a) (zeroBit b) = inactive (low (both a b))
  classify (zeroBit a) (oneBit b) = active (up (both a b))
  classify (oneBit a) (zeroBit b) = active (down (both a b))
  classify (oneBit a) (oneBit b) = inactive (high (both a b))

  exclusive : Functional → Varies → Not Lost
  exclusive f (up a) (low b) = f Y (snd b) (snd a)
  exclusive f (up a) (high b) = f N (fst a) (fst b)
  exclusive f (down a) (low b) = f N (fst b) (fst a)
  exclusive f (down a) (high b) = f Y (snd a) (snd b)

  reverseTest : Set
  reverseTest = ∀ j → P N j → P Y j → Void
  reversible : Not Lost → reverseTest
  reversible none N a b = none (low (both a b))
  reversible none Y a b = none (high (both a b))
  necessaryReverse : reverseTest → Not Lost
  necessaryReverse r (low a) = r N (fst a) (snd a)
  necessaryReverse r (high a) = r Y (fst a) (snd a)

-- Observe the child, retaining the specified row but not the parent's
-- answers. A predicate on old states can include any particular cell.
module Advance {n} (r : Rule) (g : Graph n) (x : Row n) where
  include : ∀ h → Future r g h → Future r (add g x) (add h x)
  include h eq t p = eq (step t) (next x p)

  data Possible (B : Graph n → Set) (A : Graph n → Set) : Set where
    witness : ∀ h → B h → A h → Possible B A

  Before : Graph n → Set
  Before = Future r g
  After : Graph n → Set
  After h = Future r (add g x) (add h x)

  persist : ∀ A → Possible Before A → Possible After A
  persist A (witness h eq a) = witness h (include h eq) a

  reflect : ∀ A → Not (Possible After A) → Not (Possible Before A)
  reflect A noAfter evidence = noAfter (persist A evidence)
