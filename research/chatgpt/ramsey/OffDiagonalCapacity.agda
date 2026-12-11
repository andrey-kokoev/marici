{-# OPTIONS --cubical --safe #-}
module OffDiagonalCapacity where
open import Agda.Builtin.Bool
open import Agda.Builtin.Nat using (Nat; suc; _+_)
open import Agda.Builtin.Equality
open import PivotBankEnumeration
open Banks
open import WholePivotPanel using (skip; miss; rev; keep)
open import PivotPanelQuota using (cong; inv; unflip; unedge; module From)
open import TwoPivotAccounting using (count; redCount; seq; bit)
open import DiagonalQuota using (_≤_; s; z; plus; id≤; anti; cancel; trans)
open import DiagonalIncidenceQuota using (Empty; absurd)

module Pull {n m} (g : Fin n → Fin n → Bool) (at : Fin m → Fin n) (ok : ∀ {i j} → Apart i j → Apart (at i) (at j)) where
  sub : Fin m → Fin m → Bool
  sub = λ i j → g (at i) (at j)
  lift : ∀ {c i j} → Edge sub c i j → Edge g c (at i) (at j)
  lift (edge p e) = edge (ok p) e
  tri : ∀ k → TriFree g k → TriFree sub k
  tri k no i j u ij iu ju = no _ _ _ (lift ij) (lift iu) (lift ju)
  four : ∀ k → FourFree g k → FourFree sub k
  four k no i j u v ij iu iv ju jv uv = no _ _ _ _ (lift ij) (lift iu) (lift iv) (lift ju) (lift jv) (lift uv)

module Fan {n m} (g : Fin n → Fin n → Bool) (p : Fin n) (at : Fin m → Fin n) (ok : ∀ {i j} → Apart i j → Apart (at i) (at j)) (k : Bool) (sp : ∀ i → Edge g k p (at i)) where
  open Pull g at ok
  forced : TriFree g k → ∀ {i j} → Apart i j → Edge sub (flip k) i j
  forced no {i} {j} apart = edge apart (other _ k (λ h → no p _ _ (sp i) (sp j) (edge (ok apart) h))) where
    other : ∀ x y → (x ≡ y → Empty) → x ≡ flip y
    other true true f = absurd (f refl)
    other true false f = refl
    other false true f = refl
    other false false f = absurd (f refl)
  drop4 : FourFree g k → TriFree sub k
  drop4 no i j u ij iu ju = no p _ _ _ (sp i) (sp j) (sp u) (lift ij) (lift iu) (lift ju)

cap3 : ∀ m k (f : Fin m → Fin m → Bool) → (∀ {i j} → Apart i j → Edge f k i j) → TriFree f k → m ≤ 2
cap3 0 k f yes no = z
cap3 1 k f yes no = s z
cap3 2 k f yes no = s (s z)
cap3 (suc (suc (suc m))) k f yes no = absurd (no head (tail head) (tail (tail head)) (yes ht) (yes ht) (yes (tt ht)))
cap4 : ∀ m k (f : Fin m → Fin m → Bool) → (∀ {i j} → Apart i j → Edge f k i j) → FourFree f k → m ≤ 3
cap4 0 k f yes no = z
cap4 1 k f yes no = s z
cap4 2 k f yes no = s (s z)
cap4 3 k f yes no = s (s (s z))
cap4 (suc (suc (suc (suc m)))) k f yes no = absurd (no head (tail head) (tail (tail head)) (tail (tail (tail head))) (yes ht) (yes ht) (yes ht) (yes (tt ht)) (yes (tt ht)) (yes (tt (tt ht))))

module BanksAt {n} (g : Fin (suc n) → Fin (suc n) → Bool) (p : Fin (suc n)) where
  rest = skip p
  q = partition n (λ i → g p (rest i))
  t = split q
  ra : Fin (r q) → Fin (suc n)
  ra = λ i → rest (L t i)
  ba : Fin (b q) → Fin (suc n)
  ba = λ i → rest (R t i)
  module A = Pull g ra (λ h → keep p (keepL t h))
  module B = Pull g ba (λ h → keep p (keepR t h))
  module Red = Fan g p ra (λ h → keep p (keepL t h)) true (λ i → edge (miss p _) (red q i))
  module Blue = Fan g p ba (λ h → keep p (keepR t h)) false (λ i → edge (miss p _) (blue q i))

r33 : ∀ n (g : Fin n → Fin n → Bool) → (∀ k → TriFree g k) → n ≤ 5
r33 0 g no = z
r33 (suc n) g no = s total where
  open BanksAt g head
  a = cap3 _ _ A.sub (Red.forced (no true)) (A.tri false (no false))
  b′ = cap3 _ _ B.sub (Blue.forced (no false)) (B.tri true (no true))
  total : n ≤ 4
  total with cover t | plus a b′
  ... | e | c = go e c where
    go : ∀ {u v} → u ≡ v → u ≤ 4 → v ≤ 4
    go refl h = h

regular : ∀ {n} → n ≡ 8 → (g : Fin (suc n) → Fin (suc n) → Bool) → TriFree g true → FourFree g false → ∀ p → count n (λ j → g p (skip p j)) ≡ 3
regular {n} full g nt nf p = seq (inv (redCount n (λ j → g p (skip p j)))) (anti small large) where
  open BanksAt g p
  small = cap4 _ false A.sub (Red.forced nt) (A.four false nf)
  both : ∀ k → TriFree B.sub k
  both true = B.tri true nt
  both false = Blue.drop4 nf
  lim = r33 _ B.sub both
  large : 3 ≤ r q
  large = cancel 3 (r q) 5 (carry (seq (cover t) full) (plus (id≤ (r q)) lim)) where
    carry : ∀ {u v w} → u ≡ v → u ≤ w → v ≤ w
    carry refl h = h

xor : Bool → Bool → Bool
xor true y = flip y
xor false y = y
exchange : ∀ a b c d → xor (xor a b) (xor c d) ≡ xor (xor a c) (xor b d)
exchange false false c d = refl
exchange false true false d = refl
exchange false true true d = refl
exchange true false false d = refl
exchange true false true d = unflip d
exchange true true false d = inv (unflip d)
exchange true true true d = refl
fold : ∀ n → (Fin n → Bool) → Bool
fold 0 f = false
fold (suc n) f = xor (f head) (fold n (λ j → f (tail j)))
dist : ∀ n (f h : Fin n → Bool) → fold n (λ j → xor (f j) (h j)) ≡ xor (fold n f) (fold n h)
dist 0 f h = refl
dist (suc n) f h rewrite dist n (λ j → f (tail j)) (λ j → h (tail j)) = exchange (f head) (h head) _ _
point : ∀ n (f h : Fin n → Bool) → (∀ i → f i ≡ h i) → fold n f ≡ fold n h
point 0 f h e = refl
point (suc n) f h e rewrite e head | point n (λ j → f (tail j)) (λ j → h (tail j)) (λ j → e (tail j)) = refl
odd : Nat → Bool
odd 0 = false
odd (suc n) = flip (odd n)
par : ∀ n (f : Fin n → Bool) → fold n f ≡ odd (count n f)
par 0 f = refl
par (suc n) f with f head
... | false = par n (λ j → f (tail j))
... | true = cong flip (par n (λ j → f (tail j)))
deg : ∀ {n} → (Fin n → Fin n → Bool) → Fin n → Bool
deg {suc n} g p = fold n (λ j → g p (skip p j))
pairOff : ∀ a → xor a (xor a false) ≡ false
pairOff false = refl
pairOff true = refl
extendParity : ∀ n (g : Fin (suc (suc n)) → Fin (suc (suc n)) → Bool) → (∀ i j → g i j ≡ g j i) → fold (suc n) (deg (λ j k → g (tail j) (tail k))) ≡ false → fold (suc (suc n)) (deg g) ≡ false
extendParity n g sym ih rewrite dist (suc n) (λ j → g (tail j) head) (deg (λ j k → g (tail j) (tail k))) | ih | point (suc n) (λ j → g (tail j) head) (λ j → g head (tail j)) (λ j → sym (tail j) head) = pairOff (fold (suc n) (λ j → g head (tail j)))
handshake : ∀ n (g : Fin n → Fin n → Bool) → (∀ i j → g i j ≡ g j i) → fold n (deg g) ≡ false
handshake 0 g sym = refl
handshake 1 g sym = refl
handshake (suc (suc n)) g sym = extendParity n g sym (handshake (suc n) (λ j k → g (tail j) (tail k)) (λ j k → sym (tail j) (tail k)))

nine : (g : Fin 9 → Fin 9 → Bool) → (∀ i j → g i j ≡ g j i) → TriFree g true → FourFree g false → Empty
nine g sym nt nf = clash (handshake 9 g sym) (point 9 (deg g) (λ _ → true) each) where
  each : ∀ p → deg g p ≡ true
  each p rewrite par 8 (λ j → g p (skip p j)) | regular refl g nt nf p = refl
  clash : ∀ {x} → x ≡ false → x ≡ true → Empty
  clash refl ()

first : ∀ a {b} → Fin a → Fin (a + b)
first (suc a) head = head
first (suc a) (tail i) = tail (first a i)
faith : ∀ a {b} {i j : Fin a} → Apart i j → Apart (first a {b} i) (first a {b} j)
faith (suc a) ht = ht
faith (suc a) th = th
faith (suc a) (tt p) = tt (faith a p)
short : ∀ m → (∀ b → m ≡ 9 + b → Empty) → m ≤ 8
short 0 no = z
short 1 no = s z
short 2 no = s (s z)
short 3 no = s (s (s z))
short 4 no = s (s (s (s z)))
short 5 no = s (s (s (s (s z))))
short 6 no = s (s (s (s (s (s z)))))
short 7 no = s (s (s (s (s (s (s z))))))
short 8 no = id≤ 8
short (suc (suc (suc (suc (suc (suc (suc (suc (suc b))))))))) no = absurd (no b refl)
upperRed : ∀ {m} (g : Fin m → Fin m → Bool) → (∀ i j → g i j ≡ g j i) → TriFree g true → FourFree g false → m ≤ 8
upperRed {m} g sym nt nf = short m exclude where
  exclude : ∀ b → m ≡ 9 + b → Empty
  exclude b refl = nine S.sub (λ i j → sym (first 9 i) (first 9 j)) (S.tri true nt) (S.four false nf) where
    module S = Pull g (first 9 {b}) (faith 9)
upper : ∀ {m} k (g : Fin m → Fin m → Bool) → (∀ i j → g i j ≡ g j i) → TriFree g k → FourFree g (flip k) → m ≤ 8
upper true g sym = upperRed g sym
upper false g sym nt nf = upperRed h (λ i j → cong flip (sym i j)) tri four where
  h = λ i j → flip (g i j)
  lift : ∀ {k i j} → Edge h k i j → Edge g (flip k) i j
  lift (edge a e) = edge a (unedge _ _ e)
  tri : TriFree h true
  tri i j u ij iu ju = nt i j u (lift ij) (lift iu) (lift ju)
  four : FourFree h false
  four i j u v ij iu iv ju jv uv = nf i j u v (lift ij) (lift iu) (lift iv) (lift ju) (lift jv) (lift uv)

module Quota {n} (full : suc n ≡ 16) (g : Fin (suc (suc n)) → Fin (suc (suc n)) → Bool) (free : ∀ k → FourFree g k) (sym : At.Sym g free g) where
  open From full g free sym upper public using (commonBlueQuota)
