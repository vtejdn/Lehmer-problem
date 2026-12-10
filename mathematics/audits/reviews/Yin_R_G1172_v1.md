---
author: Yin
---

# Mixed prime frequencies and the obstruction to fixed-rank approximation

An agent outside the development of this argument independently inspected the mixed-frequency inequality, the varying character boxes and both compact-profile conclusions on 2026-12-10 at 12:31 UTC.
The reviewer received the three-section text prepared for G0916 version 3 and the requested scope, without development dialogue, author explanations or an earlier finding on this argument.
At 12:33 UTC the reviewer verified that the registered version contained exactly the three-section text checked.
The reviewer had previously independently reviewed the first-coefficient estimate used from G0917 version 5.

<a id="finding"></a>
## A single prime outside the selected divisibility patterns obstructs all box sizes

The mixed-frequency lower bound holds with its stated constants.
For each choice of a fixed rank and moving generators, there is a positive lower bound for the indicated limit of approximation errors.
The compact-profile exclusions and the conditional implication for the Lehmer gap follow at the stated scope.

### Nonvanishing, congruence and the numerical bound

The \(q\) preimages of the \(q\)-th power of a nonzero root are all of its \(q\) rotations.
This proves the rotation product for \(B\) with full multiplicities and gives \(\ell_A-\ell_B=qg\).
At a root \(\alpha\) of \(Q\), the signed multiplicity is \(qk-k\).
Indeed distinct conjugates cannot have the same \(q\)-th power by the degree hypothesis, while rotated root-of-unity factors remain torsion.
If the finite signed multiset were invariant under \(p\)-th powering, every point of its support would belong to the image of the support, even after all cancellations at coincident images.
Finiteness would make the power map a permutation there.
Periodicity of the nonzero \(\alpha\) would then imply \(\alpha^{p^b-1}=1\) for some \(b>0\).
Thus \(\Delta-[p]_*\Delta\ne0\), which proves \(U\ne V\).

Full-list powering gives \(A_{[p]}\equiv A\) and \(B_{[p]}\equiv B\pmod p\), so \(U\equiv V\pmod p\).
Reversal gives constant coefficient one and preserves degree because the original constant coefficients are units.
The first unequal coefficient thus differs by a nonzero integer of modulus at least \(p\).
Both products have measure \(q(p+1)\varepsilon\), and each real reversal preserves its boundary modulus.
For \(M=2q(p+1)\varepsilon\), the coefficient inequality gives \(pe^{-M}-1\le2\|\ell_U-\ell_V\|_1\) by \(2\max(x,y)=x+y+|x-y|\).
Factoring at all \(p\) preimages gives \(\ell_U-\ell_V=q(g-pT_pg)\).
Dividing the triangle inequality by \(2pq\) recovers (1).
Both averaging operators are contractions by integration and a change of variables, yielding \(\|g_i\|_1\le2D\).
With both primes fixed, \(\varepsilon_i\to0\) now proves (2), including cases where its right side is nonpositive.

### Stabilizing divisibility with moving generators

First pass to a subsequence on which \(h_i\bmod s\) is eventually fixed for each individual prime \(s\), using its finite range.
A second diagonal procedure chooses an increasing sequence of primes on which the Boolean kernel membership stabilizes for each integer vector.
The eventual kernel \(\Lambda\) contains zero and is closed under differences, since the two membership tests and subtraction are valid at all sufficiently late primes.
As a subgroup of \(\mathbb Z^r\) it is finitely generated.
Choose one prime \(q\) late enough for all generators, so its kernel contains the whole subgroup.
When \(\Lambda=\{0\}\) any prime in the sequence works.
This choice precedes all box sizes.

For a fixed finite box, choose any sufficiently late prime \(p\ne q\) so that every vector in the box outside \(\Lambda\) misses the kernel at \(p\).
Then take \(i\) large depending on \(p,q\) along the first subsequence.
Every box frequency divisible by \(p\) is divisible by \(q\).
This includes zero, allows repeated frequencies from different vectors, and is independent of the coefficients in their span.
The operator kills each character of the box, and its \(L^1\) norm is at most two.
Applying it to the approximation error gives twice the subsequence's lower limit of the distances as an upper bound for the right side of (2).
Letting \(p\) run to infinity yields \(1/(4q)\) for the distances themselves for each \(L\).
The original upper limit in \(i\) dominates this subsequence lower limit.
It decreases as \(L\) increases and is bounded, so its limit exists and is at least \(1/(4q)\).
The prime \(q\) may depend on the generators and subsequence.
Starting with any prescribed subsequence gives the separately stated subsequence conclusion.

### Compact models and the gap implication

A fixed relatively compact family of continuous profiles on the \(r\)-torus admits, at each tolerance, a finite uniform net with simultaneous trigonometric approximations in one finite box.
Uniform errors persist after restriction to any of the argument homomorphisms, including the constant map and maps with proper image.
For a sum of \(r\) one-variable \(L^1\) profiles, approximate each compact family separately in \(L^1\) to the tolerance divided by \(r\).
Each positive integer dilation preserves Haar measure and hence the error norm, and the frequency supports of the sums lie in a common box.
In both cases convergence to the models bounds \(\|f_i\|_1\) and would make (3) vanish.
The cited two-variable example has logarithm \(\log(11+6\cos(2t)-2\cos s)\) with argument in \([3,19]\), giving the asserted positive lower bound on its measures.
If the unrestricted gap fails, degree descent supplies the requisite nontorsion minima of vanishing measure with all powers retaining degree.
Cyclotomic completion contributes zero measure, so every completion with \(k_i m(Q_i)\to0\) remains in the scope of (1).
An approximation as asserted for such a sequence would contradict (3).
Existence of those approximations remains open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Mixed prime frequencies](../../claims/Yin_C_G0916_v3.md#mixed) | Full-list multiplicities, nonvanishing, congruence, coefficient bound, operator identities and (1)–(2). |
| [Finding](#finding) | [Moving character boxes](../../claims/Yin_C_G0916_v3.md#boxes) | Both diagonal extractions, the one prime for all boxes, the limit order, the size of the lower bound and subsequences. |
| [Finding](#finding) | [Compact profiles](../../claims/Yin_C_G0916_v3.md#profiles) | Both topologies, pullbacks and degenerate frequency vectors, example and conditional gap implication. |
| [Finding](#finding) | [Integer power congruence and descent](../../claims/Yin_C_G0911_v1.md#digits) | Congruence for the full products and eligible minima supplied by failure of a positive gap. |
| [Finding](#finding) | [First unequal coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | Bound with constant coefficient one, its normalization and application after reversal. |
| [Finding](#finding) | [Full-list power logarithms](../../claims/Yin_C_G0911_v7.md#difference) | Integral factorization and the factor \(p\) for the normalized operator. |
| [Finding](#finding) | [Single-dilation exclusion](../../claims/Yin_C_G0916_v2.md#completion) | Scope of the prior one-variable comparison under completion. |
| [Finding](#finding) | [Two-variable example](../../claims/Yin_C_G0909_v3.md#example) | Actual boundary profile and its measure lower bound. |
