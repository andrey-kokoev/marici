{-# OPTIONS --safe --cubical #-}
module PGAHingeObstruction where

open import Agda.Builtin.Bool
open import Agda.Builtin.List
open import Agda.Builtin.Maybe
open import Agda.Builtin.Equality
open import Agda.Builtin.Nat using (Nat; zero; suc)
import ReflectedPGACarrier as C
import PGAMarkedReflection as M
import PGABoundaryReadback as B
import PGASupportJourney as J
import PGAInheritedRelation as I
open I using (Evidence; ev; yes; no; missing; merge)

-- Uniform local inference. Five witnesses for one color exclude that color
-- on the sixth edge. No choice of a global extension occurs here.
not : Bool → Bool
not true = false
not false = true
data Empty : Set where
flip-law : ∀ c d → (d ≡ c → Empty) → d ≡ not c
flip-law false false f with f refl
... | ()
flip-law false true _ = refl
flip-law true false _ = refl
flip-law true true f with f refl
... | ()

infer : Evidence → Evidence → Evidence → Evidence → Evidence → Evidence
infer (ev true false) (ev true false) (ev true false) (ev true false) (ev true false) = no
infer (ev false true) (ev false true) (ev false true) (ev false true) (ev false true) = yes
infer _ _ _ _ _ = missing

module LocalHinges {X L : Set} (eq : X → X → Bool) (join : X → X → L)
             (mirror : L → X → X) (metric : X → X → X → X → Bool)
             (p q : X) (rest : List X) (src : X → X → Evidence) (hs : List L) where
  module G = I.Grow eq join mirror metric
  module T = G.FromHinges p q rest src hs
  -- Recover a source from the operand by inverse reflection, not by a
  -- pair table. A shared hinge site can have several incidences: never
  -- choose its first copy. This rule requires two OUTSIDE operands.
  sources : X → List L → List X
  sources x [] = []
  sources x (l ∷ ls) with G.has T.poly (mirror l x)
  ... | true = mirror l x ∷ sources x ls
  ... | false = sources x ls
  fold : (X → Evidence) → List X → Evidence
  fold f [] = missing
  fold f (x ∷ xs) = merge (f x) (fold f xs)
  rule : X → X → X → X → Evidence
  rule u v a b with eq a b
  ... | true = missing
  ... | false = infer (src a b) (T.relation a u) (T.relation a v) (T.relation b u) (T.relation b v)
  extra : X → X → Evidence
  extra u v with C.or (eq u v) (C.or (G.has T.poly u) (G.has T.poly v))
  ... | true = missing
  ... | false = fold (λ a → fold (rule u v a) (sources v T.hinges)) (sources u T.hinges)
  relation : X → X → Evidence
  relation u v = merge (T.relation u v) (extra u v)

module Local {X L : Set} (eq : X → X → Bool) (join : X → X → L)
             (mirror : L → X → X) (metric : X → X → X → X → Bool)
             (p q : X) (rest : List X) (src : X → X → Evidence) where
  private module Base = I.Grow eq join mirror metric
  open LocalHinges eq join mirror metric p q rest src (Base.lines q (Base.close rest p)) public

module K = Local M.same M.join M.mirror I.sameLength M.p M.q M.rest I.S.source
u = M.point 2 3
v = M.point 3 2
was-open : I.S.Top.relation u v ≡ missing
was-open = refl
forced : K.relation u v ≡ no
forced = refl

-- Prove the semantic obligation with the SAME four PGA points and the
-- actual computed five premises. Only the ban on monochrome fours and
-- agreement with defined growth evidence constrain the proposed extension.
bit : Bool → Evidence
bit true = yes
bit false = no
module Extension (R : M.Point → M.Point → Bool)
  (agrees : ∀ a b c → I.S.Top.relation a b ≡ bit c → R a b ≡ c)
  (noFour : ∀ a b c d k → M.same a b ≡ false → M.same a c ≡ false → M.same a d ≡ false →
             M.same b c ≡ false → M.same b d ≡ false → M.same c d ≡ false →
             R a b ≡ k → R a c ≡ k → R a d ≡ k → R b c ≡ k → R b d ≡ k → R c d ≡ k → Empty) where
  blue : R u v ≡ false
  blue = flip-law true (R u v) (noFour M.r M.s u v true refl refl refl refl refl refl
    (agrees M.r M.s true refl) (agrees M.r u true refl) (agrees M.r v true refl)
    (agrees M.s u true refl) (agrees M.s v true refl))

known : I.Audit.tally (λ a b → I.Audit.val {M.Point} (K.relation a b)) M.expected ≡ 52
known = refl
swap : I.agrees M.expected K.relation (λ a b → K.relation b a) ≡ true
swap = refl
