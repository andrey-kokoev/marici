{-# OPTIONS --cubical --safe #-}
module ContactDuality where
open import Visibility public
open Both

-- N means selected. Work with upward families, not lists of generators.
module Sets (n : Shape) where
  FamilyOf = Row n → Set
  complement : Row n → Row n
  complement x i = opp (x i)
  twice : ∀ x → Sub {n} x (complement (complement x))
  twice x i p with x i
  ... | N = p
  ... | Y = p
  back : ∀ x → Sub {n} (complement (complement x)) x
  back x i p with x i
  ... | N = p
  ... | Y = p
  reverseSub : ∀ x y → Sub {n} x y → Sub {n} (complement y) (complement x)
  reverseSub x y sub i p = opposite Y (opp (x i)) λ q →
    exclusive N (y i) (sub i (convert (x i) q)) (other (y i) p) where
    convert : ∀ t → same Y (opp t) → same N t
    convert Y h = h
    convert N h = h
    other : ∀ t → same N (opp t) → same Y t
    other Y h = h
    other N h = h
  Up : FamilyOf → Set
  Up F = ∀ x y → Sub {n} x y → F x → F y
  Decides : FamilyOf → Set
  Decides F = ∀ x → Dec (F x)
  Dual : FamilyOf → FamilyOf
  Dual F x = Not (F (complement x))
  Below : FamilyOf → FamilyOf → Set
  Below F G = ∀ x → F x → G x
  anti : ∀ F G → Below F G → Below (Dual G) (Dual F)
  anti F G inc x h q = h (inc (complement x) q)
  upward : ∀ F → Up F → Up (Dual F)
  upward F upF x y sub h q = h (upF _ _ (reverseSub x y sub) q)
  embed : ∀ F → Up F → Below F (Dual (Dual F))
  embed F upF x p deny = deny (upF _ _ (twice x) p)
  recoverFamily : ∀ F → Up F → Decides F → Below (Dual (Dual F)) F
  recoverFamily F upF dec x dd with dec x
  ... | yes p = p
  ... | no deny with dd (λ q → deny (upF _ _ (back x) q))
  ...   | ()
  -- The antitone Galois law. No decidability is needed in this direction.
  transpose : ∀ F G → Up G → Below F (Dual G) → Below G (Dual F)
  transpose F G upG inc x gx fc = inc (complement x) fc (upG _ _ (twice x) gx)

  Gap : FamilyOf → FamilyOf → Row n → Set
  Gap F G x = Both (Dual F x) (Not (G x))
  -- No witness iff every hitting set for F belongs to G (decidable G).
  cover : ∀ F G → Decides G → (∀ x → Not (Gap F G x)) → Below (Dual F) G
  cover F G dec none x hit with dec x
  ... | yes q = q
  ... | no deny with none x (both hit deny)
  ...   | ()
  exclude : ∀ F G → Below (Dual F) G → ∀ x → Not (Gap F G x)
  exclude F G inc x (both hit deny) = deny (inc x hit)
  -- Equivalently, select a hitting set for F whose complement hits G.
  exchange : ∀ F G → Up G → ∀ x → Gap F G x → Gap G F (complement x)
  exchange F G upG x (both hit avoid) = both (λ p → avoid (upG _ _ (back x) p)) hit

  -- Without a removal limit, failure to separate in one direction is
  -- equivalent to inclusion of the original violation families.
  reflect : ∀ F H → Up F → Up H → Decides F → Below (Dual F) (Dual H) → Below H F
  reflect F H upF upH dec inc x hx = recoverFamily F upF dec x
    (anti (Dual F) (Dual H) inc x (embed H upH x hx))

module Build {n} (r : Rule) (g : Graph n) where
  open Sets n
  Boundary : Color → FamilyOf
  Boundary c x = Clique (boundary r c) (In {n} x) (Edge g c)
  upwardB : ∀ c → Up (Boundary c)
  upwardB c x y sub = Insert.mapP (Edge g c) All (boundary r c) {In {n} x} {In {n} y} sub
  decideB : ∀ c → Decides (Boundary c)
  decideB c x = cliqueDec g c (boundary r c) (In {n} x) (λ i → sameDec N (x i))
  flipIn : ∀ t → same Y t → same N (opp t)
  flipIn Y p = p
  flipIn N p = p
  unflip : ∀ t → same N (opp t) → same Y t
  unflip Y p = p
  unflip N p = p
  construction : ∀ x → Both (Pass r g x → Gap (Boundary Y) (Boundary N) x)
    (Gap (Boundary Y) (Boundary N) x → Pass r g x)
  construction x = both
    (λ pass → both (λ q → pass Y (Insert.mapP (Edge g Y) All (boundary r Y)
      {In {n} (complement x)} {λ i → same Y (x i)} (λ i → unflip (x i)) q)) (pass N))
    (λ { gap Y q → fst gap (Insert.mapP (Edge g Y) All (boundary r Y)
      {λ i → same Y (x i)} {In {n} (complement x)} (λ i → flipIn (x i)) q)
       ; gap N → snd gap })

-- Old support of a prohibited clique. All proposed sites are available.
grow : ∀ {n} → Row n → Row (step n)
grow x apex = N
grow x (old i) = x i
Violation : ∀ {n t} → Rule → Graph n → Plan n t → Sets.FamilyOf n
Violation {n} r g done x = Pick Color (λ c → Clique (step (boundary r c)) (In {n} x) (Edge g c))
Violation r g (next z p) x = Violation r (add g z) p (grow x)
upV : ∀ {n t} r (g : Graph n) (p : Plan n t) → Sets.Up n (Violation r g p)
upV {n} r g done x y sub (pick c q) = pick c
  (Insert.mapP (Edge g c) All _ {In {n} x} {In {n} y} sub q)
upV r g (next z p) x y sub = upV r (add g z) p (grow x) (grow y)
  (λ { apex h → h ; (old i) h → sub i h })
decV : ∀ {n t} r (g : Graph n) (p : Plan n t) → Sets.Decides n (Violation r g p)
decV r g (next z p) x = decV r (add g z) p (grow x)
decV {n} r g done x with cliqueDec g Y (step (boundary r Y)) (In {n} x) (λ i → sameDec N (x i))
... | yes q = yes (pick Y q)
... | no ny with cliqueDec g N (step (boundary r N)) (In {n} x) (λ i → sameDec N (x i))
...   | yes q = yes (pick N q)
...   | no nn = no λ { (pick Y q) → ny q ; (pick N q) → nn q }

deleted : ∀ {n d} → Mask n d → Row n
deleted (omit m) apex = N
deleted (retain m) apex = Y
deleted (omit m) (old i) = deleted m i
deleted (retain m) (old i) = deleted m i

support : ∀ {n d} (m : Mask n d) i → Both
  (Keep m i → In {n} (Sets.complement n (deleted m)) i)
  (In {n} (Sets.complement n (deleted m)) i → Keep m i)
support (omit m) apex = both (λ ()) (λ ())
support (retain m) apex = both (λ h → h) (λ h → h)
support (omit m) (old i) = support m i
support (retain m) (old i) = support m i

bridge : ∀ {n d t} r (g : Graph n) (p : Plan n t) (m : Mask n d) x →
  (∀ i → Both (Keep m i → In {n} x i) (In {n} x i → Keep m i)) →
  Both (Survives r g m p → Violation r g p x) (Violation r g p x → Survives r g m p)
bridge {n} r g done m x eq = both
  (λ { (pick c q) → pick c (Insert.mapP (Edge g c) All _ {Keep m} {In {n} x} (λ i → fst (eq i)) q) })
  (λ { (pick c q) → pick c (Insert.mapP (Edge g c) All _ {In {n} x} {Keep m} (λ i → snd (eq i)) q) })
bridge r g (next z p) m x eq = bridge r (add g z) p (retain m) (grow x)
  λ { apex → both (λ h → h) (λ h → h) ; (old i) → eq i }

-- Every selection can be represented by a mask, without a budget.
encode : ∀ n (x : Row n) → Pick Shape λ d → Pick (Mask n d) λ m →
  Both (Sub {n} x (deleted m)) (Sub {n} (deleted m) x)
encode end x = pick end (pick nil (both (λ ()) (λ ())))
encode (step n) x with encode n (λ i → x (old i)) | x apex in e
... | pick d (pick m (both f b)) | N = pick (step d) (pick (omit m) (both
  (λ { apex _ → unit ; (old i) → f i }) (λ { apex _ → val (x apex) e ; (old i) → b i }))) where
    val : ∀ u → u ≡ N → same N u
    val .N refl = unit
... | pick d (pick m (both f b)) | Y = pick d (pick (retain m) (both
  (λ { apex a → val (x apex) e a ; (old i) → f i }) (λ { apex () ; (old i) → b i }))) where
    val : ∀ u → u ≡ Y → same N u → Void
    val .Y refl ()

module Observe {n t d} (r : Rule) (g h : Graph n) (p : Plan n t) (m : Mask n d) where
  open Sets n
  F = Violation r g p
  H = Violation r h p
  x = deleted m
  Direction = Both (Clear r g m p) (Survives r h m p)
  Test = Gap F (Dual H) x
  from : Direction → Test
  from (both ok q) = both
    (λ v → conflict r g m p ok (snd (bridge r g p m (complement x) (support m)) v))
    (λ deny → deny (fst (bridge r h p m (complement x) (support m)) q))
  to : Test → Direction
  to (both hit avoid) = both ok survive where
    ok : Clear r g m p
    ok with inspect r g m p
    ... | first a = a
    ... | second q with hit (fst (bridge r g p m (complement x) (support m)) q)
    ...   | ()
    survive : Survives r h m p
    survive with inspect r h m p
    ... | second q = q
    ... | first a with avoid (λ v → conflict r h m p a (snd (bridge r h p m (complement x) (support m)) v))
    ...   | ()

module Unbounded {n t} (r : Rule) (g h : Graph n) (p : Plan n t) where
  open Sets n
  F = Violation r g p
  H = Violation r h p
  None = ∀ {d} (m : Mask n d) → Not (Observe.Direction r g h p m)
  sound : Below H F → None
  sound inc m q = exclude F (Dual H) (anti H F inc) (deleted m) (Observe.from r g h p m q)
  complete : None → Below H F
  complete none = reflect F H (upV r g p) (upV r h p) (decV r g p) inc where
    inc : Below (Dual F) (Dual H)
    inc x hit v with encode n x
    ... | pick d (pick m (both f b)) = none m (Observe.to r g h p m
      (both (upward F (upV r g p) x (deleted m) f hit)
        (λ deny → upward H (upV r h p) (deleted m) x b deny v)))
