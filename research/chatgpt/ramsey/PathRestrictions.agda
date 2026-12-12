{-# OPTIONS --cubical --safe #-}
module PathRestrictions where
open import Restriction
open Both

-- Rule [3,3]. The Y path is a-b-c-d. The N path is c-a-d-b.
three : Rule
three _ = end
one = step end
two = step one
threeSites = step two
four = step threeSites
pattern a = old (old (old apex))
pattern b = old (old apex)
pattern c = old apex
pattern d = apex

pair : Graph two
pair = add (add empty (λ ())) (λ _ → Y)
third : Row two
third (old _) = N
third apex = Y
fourth : Row threeSites
fourth (old _) = N
fourth apex = Y
path : Graph four
path = add (add pair third) fourth

data Index : Set where ab bc cd ac ad bd : Index
Bad : Index → Row four → Set
Bad ab x = Both (same Y (x a)) (same Y (x b))
Bad bc x = Both (same Y (x b)) (same Y (x c))
Bad cd x = Both (same Y (x c)) (same Y (x d))
Bad ac x = Both (same N (x a)) (same N (x c))
Bad ad x = Both (same N (x a)) (same N (x d))
Bad bd x = Both (same N (x b)) (same N (x d))
open Family {four} All Bad public

-- The six tests are exactly the one-row restrictions, not an approximation.
Avoid : Row four → Set
Avoid x = ∀ i → Not (Bad i x)

miss : ∀ x → Pass three path x → Avoid x
miss x p ab (both u v) = p Y (pick a (both u (pick b (both (both v unit) unit))))
miss x p bc (both u v) = p Y (pick b (both u (pick c (both (both v unit) unit))))
miss x p cd (both u v) = p Y (pick c (both u (pick d (both (both v unit) unit))))
miss x p ac (both u v) = p N (pick a (both u (pick c (both (both v unit) unit))))
miss x p ad (both u v) = p N (pick a (both u (pick d (both (both v unit) unit))))
miss x p bd (both u v) = p N (pick b (both u (pick d (both (both v unit) unit))))

check : ∀ x → Avoid x → Pass three path x
check x ok k (pick i (both u (pick j (both (both v e) _)))) = test k i j e u v where
  test : ∀ k i j → Edge path k i j → same k (x i) → same k (x j) → Void
  test Y a a ()
  test Y a b _ s t = ok ab (both s t)
  test Y b a _ s t = ok ab (both t s)
  test Y b c _ s t = ok bc (both s t)
  test Y c b _ s t = ok bc (both t s)
  test Y c d _ s t = ok cd (both s t)
  test Y d c _ s t = ok cd (both t s)
  test N a a ()
  test N a b ()
  test N b a ()
  test N b b ()
  test N b c ()
  test N a c _ s t = ok ac (both s t)
  test N c a _ s t = ok ac (both t s)
  test N a d _ s t = ok ad (both s t)
  test N d a _ s t = ok ad (both t s)
  test N b d _ s t = ok bd (both s t)
  test N d b _ s t = ok bd (both t s)

row : Color → Color → Color → Color → Row four
row w x y z a = w
row w x y z b = x
row w x y z c = y
row w x y z d = z

-- Check each parent. A new triangle would require an old pair in its link.
passPair : Pass three (add empty (λ ())) (λ _ → Y)
passPair k (pick apex (both _ (pick apex (both (both _ ()) _))))

passThird : Pass three pair third
passThird Y (pick apex (both _ (pick apex (both (both _ ()) _))))
passThird Y (pick apex (both _ (pick (old _) (both (both () _) _))))
passThird Y (pick (old _) (both () _))
passThird N (pick apex (both () _))
passThird N (pick (old apex) (both _ (pick apex (both (both () _) _))))
passThird N (pick (old apex) (both _ (pick (old apex) (both (both _ ()) _))))

passFourth : Pass three (add pair third) fourth
passFourth Y (pick apex (both _ (pick apex (both (both _ ()) _))))
passFourth Y (pick apex (both _ (pick (old _) (both (both () _) _))))
passFourth Y (pick (old _) (both () _))
passFourth N (pick apex (both () _))
passFourth N (pick (old i) (both _ (pick apex (both (both () _) _))))
passFourth N (pick (old i) (both _ (pick (old j) (both (both _ e) _)))) = no i j e where
  no : ∀ i j → Edge pair N i j → Void
  no apex apex ()
  no apex (old _) ()
  no (old _) apex ()
  no (old apex) (old apex) ()

legalPath : Legal three path
legalPath = admit {r = three} {add pair third} {fourth}
  (admit {r = three} {pair} {third}
    (admit {r = three} {add empty (λ ())} {λ _ → Y}
      (λ { k (pick apex (both _ (pick apex (both (both _ ()) _)))) }) passPair) passThird) passFourth

extendible : E (step end) three path
extendible = pick (row Y N N Y) (admit {r = three} {path} {row Y N N Y} legalPath (check _ ok)) where
  ok : Avoid (row Y N N Y)
  ok ab (both _ ())
  ok bc (both () _)
  ok cd (both () _)
  ok ac (both () _)
  ok ad (both () _)
  ok bd (both _ ())

-- The four outer restrictions each have a private violation.
onlyAB : Independent ab
onlyAB = pick (row Y Y N N) (both (both unit only) (both unit unit)) where
  only : ∀ j → Bad j (row Y Y N N) → j ≡ ab
  only ab _ = refl
  only bc (both _ ())
  only cd (both () _)
  only ac (both () _)
  only ad (both () _)
  only bd (both () _)
onlyCD : Independent cd
onlyCD = pick (row N N Y Y) (both (both unit only) (both unit unit)) where
  only : ∀ j → Bad j (row N N Y Y) → j ≡ cd
  only ab (both () _)
  only bc (both () _)
  only cd _ = refl
  only ac (both _ ())
  only ad (both _ ())
  only bd (both _ ())
onlyAC : Independent ac
onlyAC = pick (row N Y N Y) (both (both unit only) (both unit unit)) where
  only : ∀ j → Bad j (row N Y N Y) → j ≡ ac
  only ab (both () _)
  only bc (both _ ())
  only cd (both () _)
  only ac _ = refl
  only ad (both _ ())
  only bd (both () _)
onlyBD : Independent bd
onlyBD = pick (row Y N Y N) (both (both unit only) (both unit unit)) where
  only : ∀ j → Bad j (row Y N Y N) → j ≡ bd
  only ab (both _ ())
  only bc (both () _)
  only cd (both _ ())
  only ac (both () _)
  only ad (both () _)
  only bd _ = refl

-- If b,c are Y, avoiding ab,cd forces a,d to N. The converse uses ac,bd.
force : ∀ k t → Not (same k t) → same (opp k) t
force Y Y no = no unit
force Y N _ = unit
force N Y _ = unit
force N N no = no unit

omitBC : Redundant bc
omitBC x (both _ rest) (both u v) = impossible (rest ad (both left right)) where
  notAB : ab ≡ bc → Void
  notAB ()
  notCD : cd ≡ bc → Void
  notCD ()
  left : same N (x a)
  left = force Y (x a) (λ s → notAB (rest ab (both s u)))
  right : same N (x d)
  right = force Y (x d) (λ t → notCD (rest cd (both v t)))
  impossible : ad ≡ bc → Void
  impossible ()

omitAD : Redundant ad
omitAD x (both _ rest) (both u v) = impossible (rest bc (both left right)) where
  notBD : bd ≡ ad → Void
  notBD ()
  notAC : ac ≡ ad → Void
  notAC ()
  left : same Y (x b)
  left = force N (x b) (λ s → notBD (rest bd (both s v)))
  right : same Y (x c)
  right = force N (x c) (λ t → notAC (rest ac (both u t)))
  impossible : bc ≡ ad → Void
  impossible ()

cannotOmitBoth : JointWitness bc ad
cannotOmitBoth = pick (row N Y Y N) (both unit (both (both unit unit) (both (both unit unit) only))) where
  only : ∀ j → Bad j (row N Y Y N) → OneOf bc ad j
  only ab (both () _)
  only bc _ = first
  only cd (both _ ())
  only ac (both _ ())
  only ad _ = second
  only bd (both () _)
