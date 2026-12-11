{-# OPTIONS --cubical --safe #-}
module LiveGraphIso where
open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Equality
open import Agda.Builtin.Maybe

data Mark (X : Set) : Set where
  bare : Mark X
  arc : X → X → Mark X
record Graph : Set₁ where
  constructor graph
  field X : Set
        eq edge : X → X → Bool
        sites : List X
        mark : Mark X

data Slot {A : Set} : List A → Set where
  here : ∀ {x xs} → Slot (x ∷ xs)
  there : ∀ {x xs} → Slot xs → Slot (x ∷ xs)
name : ∀ {A} {xs : List A} → Slot xs → A
name {xs = x ∷ _} here = x
name (there i) = name i
Pos : Graph → Set
Pos g = Slot (Graph.sites g)
sign : (g : Graph) → Pos g → Pos g → Bool
sign g i j = Graph.edge g (name i) (name j)
data Flag : Set where
  bare : Flag
  arc : Bool → Bool → Flag
flag : (g : Graph) → Pos g → Flag
flag g i with Graph.mark g
... | bare = bare
... | arc a b = arc (Graph.eq g a (name i)) (Graph.eq g b (name i))
kind : Graph → Bool
kind g with Graph.mark g
... | bare = false
... | arc _ _ = true
record Iso (g h : Graph) : Set where
  field f : Pos g → Pos h
        inv : Pos h → Pos g
        left : ∀ i → inv (f i) ≡ i
        right : ∀ j → f (inv j) ≡ j
        markKind : kind g ≡ kind h
        marks : ∀ i → flag g i ≡ flag h (f i)
        edges : ∀ i j → sign g i j ≡ sign h (f i) (f j)

map : ∀ {A B : Set} → (A → B) → Maybe A → Maybe B
map f nothing = nothing
map f (just x) = just (f x)
cong : ∀ {A B : Set} {x y : A} (f : A → B) → x ≡ y → f x ≡ f y
cong f refl = refl
bool : (a b : Bool) → Maybe (a ≡ b)
bool true true = just refl
bool false false = just refl
bool _ _ = nothing
flags : (a b : Flag) → Maybe (a ≡ b)
flags bare bare = just refl
flags (arc a b) (arc c d) with bool a c | bool b d
... | just refl | just refl = just refl
... | _ | _ = nothing
flags _ _ = nothing
slots : ∀ {A} {xs : List A} (i j : Slot xs) → Maybe (i ≡ j)
slots here here = just refl
slots (there i) (there j) = map (cong there) (slots i j)
slots _ _ = nothing
all : ∀ {A} {xs : List A} {P : Slot xs → Set} → ((i : Slot xs) → Maybe (P i)) → Maybe ((i : Slot xs) → P i)
all {xs = []} f = just λ ()
all {xs = _ ∷ _} f with f here | all (λ j → f (there j))
... | just a | just b = just λ { here → a ; (there j) → b j }
... | _ | _ = nothing
verify : (g h : Graph) (f : Pos g → Pos h) (inv : Pos h → Pos g) → Maybe (Iso g h)
verify g h f inv with bool (kind g) (kind h) | all (λ i → slots (inv (f i)) i) | all (λ j → slots (f (inv j)) j) | all (λ i → flags (flag g i) (flag h (f i))) | all (λ i → all (λ j → bool (sign g i j) (sign h (f i) (f j))))
... | just k | just l | just r | just m | just e = just record { f = f ; inv = inv ; left = l ; right = r ; markKind = k ; marks = m ; edges = e }
... | _ | _ | _ | _ | _ = nothing
zipSlot : ∀ {A B} {xs : List A} (ys : List B) → Slot xs → Maybe (Slot ys)
zipSlot [] _ = nothing
zipSlot (_ ∷ _) here = just here
zipSlot (_ ∷ ys) (there i) = map there (zipSlot ys i)
find : ∀ {X : Set} (eq : X → X → Bool) (x : X) (xs : List X) → Maybe (Slot xs)
find eq x [] = nothing
find eq x (y ∷ ys) with eq x y
... | true = just here
... | false = map there (find eq x ys)
via : (g h : Graph) → List (Graph.X g) → List (Graph.X h) → Pos g → Maybe (Pos h)
via g h xs ys i with find (Graph.eq g) (name i) xs
... | nothing = nothing
... | just n with zipSlot ys n
...   | nothing = nothing
...   | just m = find (Graph.eq h) (name m) (Graph.sites h)
try : (g h : Graph) → (Pos g → Maybe (Pos h)) → (Pos h → Maybe (Pos g)) → Maybe (Iso g h)
try g h f inv with all f | all inv
... | just p | just q = verify g h p q
... | _ | _ = nothing
