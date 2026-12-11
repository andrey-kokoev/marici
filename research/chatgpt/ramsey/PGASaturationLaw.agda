{-# OPTIONS --safe --cubical #-}
module PGASaturationLaw where

open import Agda.Builtin.Nat using (Nat; zero; suc; _+_; _*_; _-_; _==_)
open import Agda.Builtin.Bool
open import Agda.Builtin.Maybe
open import Agda.Builtin.Equality

-- An upper bound on R(a,b), not a table of extremal graphs. If both
-- predecessor bounds are even, equality at their sum minus one would
-- give an odd-order graph regular of odd degree (handshake parity).
even : Nat → Bool
even zero = true
even (suc zero) = false
even (suc (suc n)) = even n
combine : Nat → Nat → Nat
combine a b with even a | even b
... | true | true = (a + b) - 1
... | _ | _ = a + b
-- Indexed by (a-1,b-1). Nested recursion decreases the first argument
-- between rows and the second within each row.
bound : Nat → Nat → Nat
bound zero _ = 1
bound (suc a) = row where
  row : Nat → Nat
  row zero = 1
  row (suc b) = combine (bound a (suc b)) (row b)

record Quotas : Set where
  constructor slots
  field common mixed opposite : Nat

-- Input k is the prohibited uniform order; n counts current sites.
-- No quotas unless BOTH the degree bound and triangle sum saturate.
-- In a legal total extension, each sign-degree is at most d, and the
-- common same-sign neighborhood of an anchor edge has size at most h.
-- At n=2d+1 all degrees equal d. Six times the uniform triangle count
-- is n(n-1)(n-2) - 3nd². Twice the sum of all edge caps is n(n-1)h.
-- Equality forces every individual edge to attain its cap. The test below
-- uses addition, so a truncated subtraction cannot fake equality.
quotas : Nat → Nat → Maybe Quotas
quotas (suc (suc (suc i))) n with n == suc (d + d) | triples == incidence where
  k′ = suc (suc i)
  d = bound (suc i) k′ - 1
  h = bound i k′ - 1
  triples = n * (n - 1) * (n - 2)
  incidence = 3 * n * d * d + n * (n - 1) * h
... | true | true = just (slots h m ((n - 2) - (h + m + m))) where
  k′ = suc (suc i)
  h = bound i k′ - 1
  m = (bound (suc i) k′ - 2) - h
... | _ | _ = nothing
quotas _ _ = nothing

pentagon : quotas 3 5 ≡ just (slots 0 1 1)
pentagon = refl
peak : quotas 4 17 ≡ just (slots 3 4 4)
peak = refl
not-saturated : quotas 4 16 ≡ nothing
not-saturated = refl
