# A finite order suffices: lemma-level proof table

Source: F. P. Ramsey, [On a Problem of Formal Logic](../../../references/1930-ramsey.pdf), §1, Theorem B via Theorem C, pp. 267–269. This is a reconstruction with sufficient bounds, not a quotation or a claim of sharpness.

## Predicates and order of choice

For positive r, n, μ, let B(r,n,μ) mean: there exists a finite N ≥ n such that for every set V of size at least N and every colouring of its r-element subsets with μ colours, there exist an n-set H ⊆ V and a colour i such that every r-subset of H has colour i. Choose N before V and the colouring; choose H and i afterwards. If n < r the condition is empty and N = n suffices.

For r,a,k ≥ 1, let C(r,a,k) mean: there exists a finite N ≥ a+k such that for every such V and every **two-colouring**, there exist disjoint A,K ⊆ V of sizes a,k and a colour i such that every r-subset of A ∪ K meeting A has colour i. Sets wholly in K impose no condition. We use this predicate also when a+k < r, in which case its condition is empty.

In the table a star denotes universal quantification over the positive sizes in that position. Gentzen sequents and Hehner Boolean laws record the **same** inference. The bound or proof in the last column justifies it.

| Step and domain | Gentzen | Hehner | Bound or justification |
|---|---|---|---|
| 1. Rank base, n ≥ 1 | `⊢ B(1,n,2)` | `B(1,n,2) = true` | Take N = 2n−1. One colour contains at least n points. |
| 2. Single selected point, r ≥ 2, k ≥ 1 | `B(r−1,k,2) ⊢ C(r,1,k)` | `B(r−1,k,2) ⇒ C(r,1,k)` | If M suffices on the left, take N = M+1. Fix x. Colour each (r−1)-subset of V outside x by its colour with x added. A monochromatic k-set for this induced colouring is the required reserve. |
| 3. Extend or switch colour, r ≥ 2, a ≥ 2 | `C(r,1,*), C(r,a−1,*) ⊢ C(r,a,k)` | `C(r,1,*) ∧ C(r,a−1,*) ⇒ C(r,a,k)` | The bound is a sufficient order for C(r,a−1,tₐ), with tₐ fixed before the colouring as below. |
| 4. Close the rank step, n ≥ r ≥ 2 | `C(r,n−r+1,r−1) ⊢ B(r,n,2)` | `C(r,n−r+1,r−1) ⇒ B(r,n,2)` | Use the same N. The reserve has only r−1 points, so every r-subset of the n-set A ∪ K meets A. For n < r use N = n directly. |
| 5. One colour | `⊢ B(r,n,1)` | `B(r,n,1) = true` | Take N = n. |
| 6. Colour step, μ ≥ 3 | `B(r,*,2), B(r,n,μ−1) ⊢ B(r,n,μ)` | `B(r,*,2) ∧ B(r,n,μ−1) ⇒ B(r,n,μ)` | First choose t ≥ n sufficient for B(r,n,μ−1). Then choose N sufficient for B(r,t,2). Group the colours as one versus the rest. In the first case take any n of the t points; in the second apply the (μ−1)-colour guarantee on those t points. |

## Proof of row 3

1. For each t let F(t) be the least sufficient order for C(r,1,t). The first premise gives a finite F(t) ≥ t+1. Set t₀ = max(k,r−1) and tⱼ₊₁ = F(tⱼ) for j = 0,…,a−1. Choose N sufficient for C(r,a−1,tₐ) by the second premise. No choice so far uses the colouring.
2. Now take any colouring at order at least N. Obtain an (a−1)-set A′ and a disjoint tₐ-point reserve U. Call their guaranteed colour red. If some x ∈ U has a k-set K ⊆ U outside x such that all r-sets through x in {x} ∪ K are red, take A = A′ ∪ {x}. Every required set meeting A′ is red by the old guarantee; each remaining required set contains x and is red by the new one.
3. Otherwise there is **no** such red choice anywhere in U. Starting with U, use C(r,1,tⱼ) successively for j = a−1,…,0. At each step keep the single selected point and continue inside its disjoint tⱼ-point reserve. The step's colour cannot be red: any k points of this reserve would give the red choice excluded in U. Hence every step gives blue.
4. Discard A′. Take the a newly selected points for A and any k points of the final reserve for K. Each r-subset of A ∪ K meeting A contains an earliest selected point; every other member belonged to that point's reserve. Thus the subset is blue. This proves C(r,a,k) in the second case as well.

## Close the inductions

Row 1 proves B(1,n,2) for **all n**. Assume B(r−1,n,2) for all n. Row 2 proves C(r,1,k) for **all k**. Induct on a with the hypothesis C(r,a−1,k) for **all k**, not just the requested k: row 3 needs it at tₐ. Row 4 then gives B(r,n,2) for all n. This closes induction on r. Finally, row 5 covers μ = 1; the completed rank induction covers μ = 2. Row 6 closes induction on μ. Thus B(r,n,μ) holds for every positive r,n,μ.
