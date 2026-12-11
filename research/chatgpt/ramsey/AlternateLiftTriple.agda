{-# OPTIONS --cubical --safe #-}
module AlternateLiftTriple where

open import Agda.Builtin.Bool
open import Agda.Builtin.Equality
import PairForwardSeed as P
import ComplementArmLift as L
open import PairSeedReplay using (old; arm; hub)

data Guest : Set where a b c : Guest
row : Guest → L.Site → Bool
row a (old (P.old _)) = true
row a (old (P.arm P.right)) = true
row b (old (P.old P.left)) = true
row b (old P.hub) = true
row b (old (P.arm P.left)) = true
row b (arm (P.old P.left)) = true
row c (old (P.arm _)) = true
row c (old P.hub) = true
row c (arm (P.arm P.right)) = true
row c (arm P.hub) = true
row c hub = true
row _ _ = false
link : Guest → Guest → Bool
link a b = true
link a c = true
link b a = true
link c a = true
link _ _ = false
same : Guest → Guest → Bool
same a a = true
same b b = true
same c c = true
same _ _ = false

data Site : Set where keep : L.Site → Site ; add : Guest → Site
edge eq : Site → Site → Bool
edge (keep x) (keep y) = L.result x y
edge (keep x) (add y) = row y x
edge (add x) (keep y) = row x y
edge (add x) (add y) = link x y
eq (keep x) (keep y) = L.eq x y
eq (add x) (add y) = same x y
eq _ _ = false
sites : (Site → Bool) → Bool
sites f = P.and (L.allSites (λ x → f (keep x))) (P.and (f (add a)) (P.and (f (add b)) (f (add c))))
clear : Site → Site → Site → Site → Bool
clear x y z w = P.or repeated (L.flip mono) where
  repeated = P.or (eq x y) (P.or (eq x z) (P.or (eq x w) (P.or (eq y z) (P.or (eq y w) (eq z w)))))
  k = P.iff (edge x y)
  mono = P.and (k (edge x z)) (P.and (k (edge x w)) (P.and (k (edge y z)) (P.and (k (edge y w)) (k (edge z w)))))
legal : sites (λ x → sites (λ y → sites (λ z → sites (clear x y z)))) ≡ true
legal = refl
