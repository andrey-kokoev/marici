{-# OPTIONS --cubical --safe #-}
module ObservationRepair where
open import ContactDuality hiding (necessary)
open Both

-- Each template has its own family of forbidden supports. Include common
-- structural conflicts in EVERY family if the full proposal can fail.
module Alternatives (n : Shape) (T : Set) (support : T → Sets.FamilyOf n) where
  open Sets n
  Blocked : T → FamilyOf
  Blocked t s = Pick (Row n) (λ d → Both (support t d) (Sub {n} d s))
  Works : FamilyOf
  Works s = Pick T (λ t → Not (Blocked t s))
  Lost : FamilyOf
  Lost s = ∀ t → Blocked t s

  restrict : ∀ s w → Sub {n} w s → Works s → Works w
  restrict s w sub (pick t ok) = pick t λ { (pick d (both p inc)) →
    ok (pick d (both p (λ i h → sub i (inc i h)))) }
  clash : ∀ s → Lost s → Not (Works s)
  clash s loss (pick t ok) = ok (loss t)

  -- Every active support of this template must use the specified site.
  Private : Row n → Site n → Set
  Private s i = Pick T (λ t → ∀ d → support t d → Sub {n} d s → In {n} d i)
  Critical : FamilyOf
  Critical s = Both (Lost s) (∀ i → In {n} s i → Private s i)
  LeastLoss : FamilyOf
  LeastLoss s = Both (Lost s) (∀ w → Sub {n} w s → Lost w → Sub {n} s w)

  sufficient : ∀ s → Critical s → LeastLoss s
  sufficient s (both loss priv) = both loss check where
    check : ∀ w → Sub {n} w s → Lost w → Sub {n} s w
    check w sub blocked i h with priv i h
    ... | pick t need with blocked t
    ...   | pick d (both p inc) = inc i (need d p (λ j a → sub j (inc j a)))

  erase : Row n → Site n → Row n
  erase s i j with equalSite n i j
  ... | yes _ = Y
  ... | no _ = s j
  smaller : ∀ s i → Sub {n} (erase s i) s
  smaller s i j h with equalSite n i j
  ... | yes _ with h
  ...   | ()
  smaller s i j h | no _ = h
  absent : ∀ s i → Not (In {n} (erase s i) i)
  absent s i h with equalSite n i i
  ... | yes _ = h
  ... | no deny = deny refl
  skip : ∀ s i d → Sub {n} d s → Not (In {n} d i) → Sub {n} d (erase s i)
  skip s i d inc out j h with equalSite n i j
  ... | no _ = inc j h
  ... | yes refl = out h

  -- Finiteness is needed only to supply the positive alternative.
  necessary : (resolve : ∀ w → Choice (Lost w) (Works w)) → ∀ s → LeastLoss s → Critical s
  necessary resolve s (both loss least) = both loss check where
    check : ∀ i → In {n} s i → Private s i
    check i h with resolve (erase s i)
    ... | first bad with absent s i (least _ (smaller s i) bad i h)
    ...   | ()
    check i h | second (pick t ok) = pick t need where
      need : ∀ d → support t d → Sub {n} d s → In {n} d i
      need d p sub with sameDec N (d i)
      ... | yes q = q
      ... | no deny with ok (pick d (both p (skip s i d sub deny)))
      ...   | ()

  -- A repair is a set of proposals to omit, not a recoloring.
  Repair : FamilyOf
  Repair r = Works (complement r)
  dual : (resolve : ∀ w → Choice (Lost w) (Works w)) → ∀ r →
    Both (Repair r → Dual Lost r) (Dual Lost r → Repair r)
  dual resolve r = both (λ ok loss → clash _ loss ok) recover' where
    recover' : Dual Lost r → Repair r
    recover' deny with resolve (complement r)
    ... | second ok = ok
    ... | first loss with deny loss
    ...   | ()

  Minimal : FamilyOf → FamilyOf
  Minimal F r = Both (F r) (∀ q → Sub {n} q r → F q → Sub {n} r q)
  Local : T → FamilyOf
  Local t = Dual (Blocked t)
  -- A local minimum need not be a global minimum. Compare ALL templates.
  Frontier : FamilyOf
  Frontier r = Both (Pick T (λ t → Minimal (Local t) r))
    (∀ t q → Sub {n} q r → Local t q → Sub {n} r q)
  extract : ∀ r → Minimal Repair r → Frontier r
  extract r (both (pick t ok) least) = both (pick t (both ok
    (λ q sub p → least q sub (pick t p)))) (λ u q sub p → least q sub (pick u p))
  combine : ∀ r → Frontier r → Minimal Repair r
  combine r (both (pick t (both ok _)) least) = both (pick t ok)
    (λ { q sub (pick u p) → least u q sub p })

  -- A single template can certify several sites only inside one support.
  Certifies : T → Row n → Row n → Set
  Certifies t s b = ∀ i → In {n} b i → ∀ d → support t d → Sub {n} d s → In {n} d i

  -- Take shape to be the family of monochromatic subsets, for example.
  -- The supporting color can vary across templates and across supports.
  certificateShape : (shape : FamilyOf) →
    (∀ d b → Sub {n} b d → shape d → shape b) →
    (∀ t d → support t d → shape d) →
    ∀ s → Lost s → ∀ t b → Certifies t s b → shape b
  certificateShape shape down shaped s loss t b cert with loss t
  ... | pick d (both p sub) = down d b (λ i h → cert i h d p sub) (shaped t d p)

  noSingle : (shape : FamilyOf) →
    (∀ d b → Sub {n} b d → shape d → shape b) →
    (∀ t d → support t d → shape d) →
    ∀ s → Lost s → Not (shape s) → Not (Pick T (λ t → Certifies t s s))
  noSingle shape down shaped s loss outside (pick t cert) =
    outside (certificateShape shape down shaped s loss t s cert)

  -- Keep the original coordinate set. Accepted sites cannot be omitted.
  Avoid : Row n → FamilyOf
  Avoid a r = Sub {n} r (complement a)
  Allowed : Row n → FamilyOf
  Allowed a r = Both (Repair r) (Avoid a r)
  filterLaw : ∀ a r → Both
    (Minimal (Allowed a) r → Both (Minimal Repair r) (Avoid a r))
    (Both (Minimal Repair r) (Avoid a r) → Minimal (Allowed a) r)
  filterLaw a r = both forward' backward' where
    forward' : Minimal (Allowed a) r → Both (Minimal Repair r) (Avoid a r)
    forward' (both (both p free) least) = both (both p
      (λ q sub ok → least q sub (both ok (λ i h → free i (sub i h))))) free
    backward' : Both (Minimal Repair r) (Avoid a r) → Minimal (Allowed a) r
    backward' (both (both p least) free) = both (both p free)
      (λ q sub ok → least q sub (fst ok))
