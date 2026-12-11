{-# OPTIONS --safe --cubical #-}
module PGASeedMetricLaw where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
import PGAInheritedRelation as I
import PGAMarkedReflection as M

-- Cyclic order of the five seed sites; names do not denote chart coordinates.
data V : Set where P Q R S N : V
cases : ∀ {F : V → Set} → F P → F Q → F R → F S → F N → (x : V) → F x
cases p q r s n P = p
cases p q r s n Q = q
cases p q r s n R = r
cases p q r s n S = s
cases p q r s n N = n

data Kind : Set where loop side shortDiagonal longDiagonal : Kind
kind : V → V → Kind
kind P P = loop
kind Q Q = loop
kind R R = loop
kind S S = loop
kind N N = loop
kind P R = shortDiagonal
kind R P = shortDiagonal
kind P S = shortDiagonal
kind S P = shortDiagonal
kind Q S = shortDiagonal
kind S Q = shortDiagonal
kind R N = shortDiagonal
kind N R = shortDiagonal
kind Q N = longDiagonal
kind N Q = longDiagonal
kind _ _ = side

-- Only nontrivial seed edges are colored. The metric term in
-- Grow.FromHinges.relation copies the mark on a positive congruence query.
cycleColor : Kind → I.Evidence
cycleColor loop = I.missing
cycleColor side = I.yes
cycleColor shortDiagonal = I.no
cycleColor longDiagonal = I.no

module Law (hit : V → V → Bool) where
  -- hit x y means that the segment xy has the length of PQ.
  metric : V → V → I.Evidence
  metric x y with hit x y
  ... | true = I.yes
  ... | false = I.missing

  record LengthClasses : Set where
    field
      short : ∀ x y → kind x y ≡ shortDiagonal → hit x y ≡ hit P R
      long  : ∀ x y → kind x y ≡ longDiagonal → hit x y ≡ hit Q N
  record Separated : Set where
    field
      pr : hit P R ≡ false
      qn : hit Q N ≡ false

  -- Ignore loops exactly as the distinct-site guard of the growth rule does.
  data Edge : Kind → Set where
    s : Edge side
    d : Edge shortDiagonal
    l : Edge longDiagonal
  PreservesSeed = ∀ x y → Edge (kind x y) → I.merge (cycleColor (kind x y)) (metric x y) ≡ cycleColor (kind x y)

  trans : ∀ {a b c : Bool} → a ≡ b → b ≡ c → a ≡ c
  trans refl q = q
  sufficient : LengthClasses → Separated → PreservesSeed
  sufficient classes sep x y e with kind x y in k | e
  ... | side | s with hit x y
  ...   | true = refl
  ...   | false = refl
  sufficient classes sep x y e | shortDiagonal | d rewrite trans (LengthClasses.short classes x y k) (Separated.pr sep) = refl
  sufficient classes sep x y e | longDiagonal | l rewrite trans (LengthClasses.long classes x y k) (Separated.qn sep) = refl

  necessary : PreservesSeed → Separated
  necessary ok = record { pr = exclude P R (ok P R d) ; qn = exclude Q N (ok Q N l) } where
    exclude : ∀ x y → I.merge I.no (metric x y) ≡ I.no → hit x y ≡ false
    exclude x y eq with hit x y
    exclude x y () | true
    ... | false = refl

point : V → M.Point
point P = M.p
point Q = M.q
point R = M.r
point S = M.s
point N = M.a
hit : V → V → Bool
hit x y = I.sameLength M.p M.q (point x) (point y)
module Chart = Law hit

rep : Kind → V → V → Bool
rep loop x y = hit x y
rep side x y = hit x y
rep shortDiagonal _ _ = hit P R
rep longDiagonal _ _ = hit Q N

-- Exhaust the named source vertices only in the concrete proof.
table : ∀ x y → hit x y ≡ rep (kind x y) x y
table = cases (cases refl refl refl refl refl) (cases refl refl refl refl refl)
              (cases refl refl refl refl refl) (cases refl refl refl refl refl)
              (cases refl refl refl refl refl)
short : ∀ x y → kind x y ≡ shortDiagonal → hit x y ≡ hit P R
short x y eq with table x y
... | t rewrite eq = t
long : ∀ x y → kind x y ≡ longDiagonal → hit x y ≡ hit Q N
long x y eq with table x y
... | t rewrite eq = t
chart-law : Chart.PreservesSeed
chart-law = Chart.sufficient (record { short = short ; long = long }) (record { pr = refl ; qn = refl })

-- Link the five-site abstraction to the relation actually used on the chart.
source : ∀ x y → I.S.source (point x) (point y) ≡ cycleColor (kind x y)
source = cases (cases refl refl refl refl refl) (cases refl refl refl refl refl)
               (cases refl refl refl refl refl) (cases refl refl refl refl refl)
               (cases refl refl refl refl refl)
