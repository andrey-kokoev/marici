{-# OPTIONS --cubical --safe #-}
module PivotPanelQuota where
open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
open import Agda.Builtin.Nat using (Nat; suc; _+_)
open import Agda.Builtin.List
open import PivotBankEnumeration
open Banks
open import TwoPivotAccounting using (count; bit; and; seq; up)
open import WholePivotPanel using (module Panel; skip)
open import DiagonalIncidenceQuota using (complement)
open import DiagonalQuota using (_≤_; rs; quota; sum)
cong : ∀ {A B : Set} (f : A → B) {x y} → x ≡ y → f x ≡ f y
cong f refl = refl
inv : ∀ {A : Set} {x y : A} → x ≡ y → y ≡ x
inv refl = refl
unflip : ∀ x → flip (flip x) ≡ x
unflip true = refl
unflip false = refl
unedge : ∀ x k → flip x ≡ k → x ≡ flip k
unedge true .false refl = refl
unedge false .true refl = refl
comps : ∀ n (f : Fin n → Bool) → count n f + count n (λ i → flip (f i)) ≡ n
comps 0 f = refl
comps (suc n) f with f head
... | true = up (comps n (λ i → f (tail i)))
... | false = seq (rs _ _) (up (comps n (λ i → f (tail i))))
-- On the reversed coloring, select exactly the original left bank.
filterL : ∀ {n r b} (t : Split n r b) (p a d : Fin n → Bool) → (∀ i → p (L t i) ≡ true) → (∀ i → p (R t i) ≡ false) → (∀ i → a i ≡ d i) → count n (λ i → and (flip (flip (p i))) (flip (flip (a i)))) ≡ count r (λ j → d (L t j))
filterL done p a d l r e = refl
filterL (right t) p a d l r e rewrite r head = filterL t (λ j → p (tail j)) (λ j → a (tail j)) (λ j → d (tail j)) l (λ j → r (tail j)) (λ j → e (tail j))
filterL (left t) p a d l r e rewrite l head | unflip (a head) | e head | filterL t (λ j → p (tail j)) (λ j → a (tail j)) (λ j → d (tail j)) (λ j → l (tail j)) r (λ j → e (tail j)) = refl

slots : ∀ {A : Set} n → (Fin n → A) → List A
slots 0 e = []
slots (suc n) e = e head ∷ slots n (λ i → e (tail i))
readSlots : ∀ {A : Set} n (e : Fin n → A) (f : A → Bool) → sum (slots n e) (λ x → bit (f x)) ≡ count n (λ i → f (e i))
readSlots 0 e f = refl
readSlots (suc n) e f rewrite readSlots n (λ i → e (tail i)) f = refl
extract : ∀ {n} (x : Fin (suc n)) (f : Fin (suc n) → Bool) → bit (f x) + count n (λ j → f (skip x j)) ≡ count (suc n) f
extract head f = refl
extract {suc n} (tail x) f rewrite DiagonalQuota.swap (bit (f (tail x))) (bit (f head)) (count n (λ j → f (tail (skip x j)))) | extract x (λ j → f (tail j)) = refl

exact : ∀ {r b} → r ≡ 8 → b ≡ 8 → (f : Fin r → Fin b → Bool) → (∀ x → count b (f x) ≤ 4) → (∀ y → 4 ≤ count r (λ x → f x y)) → ∀ x → count b (f x) ≡ 4
exact refl refl f hi lo x = seq (inv (readBank (f x))) (quota x rest (λ i j → bit (f i j)) 4 rows cols) where
  rest = slots 7 (skip x)
  readBank : ∀ h → sum (x ∷ rest) (λ i → bit (h i)) ≡ count 8 h
  readBank h = seq (cong (λ n → bit (h x) + n) (readSlots 7 (skip x) h)) (extract x h)
  rows : ∀ i → sum (x ∷ rest) (λ j → bit (f i j)) ≤ 4
  rows i rewrite readBank (f i) = hi i
  cols : ∀ j → 4 ≤ sum (x ∷ rest) (λ i → bit (f i j))
  cols j rewrite readBank (λ i → f i j) = lo j

module From {n} (full : suc n ≡ 16) (g : Fin (suc (suc n)) → Fin (suc (suc n)) → Bool) (free : ∀ k → FourFree g k) (sym : At.Sym g free g) (upper : At.Bound g free) where
  open Panel full g free sym upper
  module Sizes = At.Capacity g free sym upper full
  opp : Fin (suc (suc n)) → Fin (suc (suc n)) → Bool
  opp = λ i j → flip (g i j)
  lift : ∀ {k i j} → Edge opp k i j → Edge g (flip k) i j
  lift (edge h e) = edge h (unedge _ _ e)
  legal : ∀ k → FourFree opp k
  legal k i j u v ij iu iv ju jv uv = free (flip k) i j u v (lift ij) (lift iu) (lift iv) (lift ju) (lift jv) (lift uv)
  module Opp = Panel full opp legal (λ i j → cong flip (sym i j)) upper
  link : Fin (r q) → Fin (b q) → Bool
  link x y = g (tail (L (split q) x)) (tail (R (split q) y))
  module Col (y : Fin (b q)) where
    j = R (split q) y
    blueEdge : flip (p j) ≡ true
    blueEdge rewrite blue q y = refl
    module M = Opp.Mark j blueEdge
    d : Fin (suc n) → Bool
    d = λ i → g (tail i) (tail j)
    hi : count (r q) (λ x → link x y) ≤ 4
    hi = carry (filterL (split q) p (λ i → g (tail j) (tail i)) d (red q) (blue q) (λ i → sym (tail j) (tail i))) M.raw where
      carry : ∀ {u v} → u ≡ v → u ≤ 4 → v ≤ 4
      carry refl h = h
    lo = complement _ _ (seq (comps (r q) (λ x → link x y)) Sizes.redSize) hi
  commonBlueQuota : ∀ x → count (b q) (λ y → flip (link x y)) ≡ 4
  commonBlueQuota = exact Sizes.redSize Sizes.blueSize (λ x y → flip (link x y)) Row.bound Col.lo
