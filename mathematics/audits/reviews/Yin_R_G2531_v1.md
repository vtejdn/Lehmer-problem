---
author: Yin
---

# Independent review of separation from signed cyclotomic products

## Finding

On 2026-12-28T15:01 UTC an isolated agent for Yin independently checked the full mathematical body of [the separation claim](../../claims/Yin_C_G0147_v204.md#separation) at commit `66228991eb61bb27c5e831d667a04f37f5c89172`.
The SHA-256 digest of the UTF-8 text before the assessment history, with LF line endings and trailing whitespace replaced by one LF, was `190C5E17F24930418B89C512D6D2439F2F13F692C9D8817447D466DD6D3FCC0A`.
The reviewer had no role in developing the proof and reported initial findings from the mathematical texts before consulting dependency decisions and source evidence.
No prior verdict on this claim, development discussion or author defense entered the review.

**Mathematical finding.**
Both inequalities and all stated consequences hold for normalized arclength and sufficiently small positive total measure.
The constants are uniform in both integer inputs, the cyclotomic corrections, the real center and the complex presentation up to scalar and monomial.
The argument needs a surviving nontorsion zero or pole of the initial quotient.
It gives neither a positive gap for Mahler measure nor an upper bound on the positive logarithmic integral.

**Orders and removal of substitutions.**
The product of two primitive integer polynomials stays nonzero modulo each prime, and the constant terms in a factorization of either input multiply to a unit.
The cyclotomic factorization of \(1-z^j\) and inversion thus give integral signed multiplicities.
The positive and negative parts of the reduced divisor determine the two constant-one polynomials separately.
Invariance under \(\boldsymbol\mu_p\) would force every occupied exponent of both to be divisible by \(p\).
At a discrepancy, the inverse of a point with nonzero order is a nonzero nontorsion algebraic integer, hence has a conjugate outside the unit disk.
Extending the embedding to the other point and the rotation preserves the discrepancy, including a possible zero order.
The map on rotation groups induced by the removed exponent \(a\) has image of order \(p\) on \(\boldsymbol\mu_{p^{e_p+1}}\).

Writing \(S=I-V_p/p\), one has \(J_p^e=S^{-1}T_p^e S\), so the norm loss per prime is at most \((p+1)/(p-1)\) independently of \(e\).
The product is bounded since \(\sum_{p\in\Pi}1/p=O(1)\).
The preimage product gives \(T_pw_j=w_j/p\) for \(p\nmid j\), precisely canceling \(T_pV_pw_j/p\), while \(J_pV_p=I\) handles all remaining factors.
Constants and means are preserved, and all boundary singularities are square integrable.
This proves (3) without taking any fractional power of the correction.

**Sparse presentations and rotations.**
For \(m\ge2\) terms, normalization by the supremum and the measurable-set inequality give a second moment at most \(2A_*(m-1)^2\) by integrating the sublevel bound.
One term contributes zero and two monomials cannot represent the prescribed divisor.
Centering removes the scalar, so (4) applies even with common factors.
Under the negation of (2), \(sM^2\le16s\exp(4c_*\sqrt L)=o(Y/\log Y)\).
Each deletion exhausts one pair permanently.
If no pair survived, both polynomials would transform by scalars under each remaining rotation group, contradicting the discrepancy.
Before each allocation at most \(s(M-1)\) primes have been used, so each surviving pair gets one distinguishing prime in every block.
Thus every nonempty union preserves the full partition.

On the chosen orbit the residue components transform by scalars and have constant orders.
At the minimum order, the Taylor coefficient of the rotated polynomial is a sum of distinct characters with nonzero coefficients indexed by the minimizing components.
With \(m\le N<Y\) characters the zero proportion is at most \((m-1)/Y\), also for one character and for repeated prime factors of the group order.
The union bound costs at most \(2(2^s-1)(N-1)/Y<1\) since \((\log 2)/8+c_*<1\).
The product of differences therefore detects the exceptional order at \(x\).
Telescoping selects one prime per block, and a component mapping to the identity under \(a\)-th powering would kill that summand.
Maximality of the radius gives the required invariance on every strictly larger interior circle after powering.

**Proper divisors and the quadratic bound.**
For each \(k\mid r\) with \(k<r\), choose a prime \(p\mid r/k\).
For each \(b\mid k\), \(b>1\), rotation by \(\zeta_p^{b^{-1}\bmod p}\) maps a fiber bijectively onto the fiber over the \(\zeta_p\)-rotated target.
The source radius \(\eta^{1/b}\) lies strictly between \(\eta\) and one.
Only \(b=1\) survives the mixed difference at \(\eta\), with coefficient \(\mu_{\rm M}(k)=\pm1\), including \(k=1\).
This supplies noncancellation even when powered roots coincide.
The Frobenius congruences apply to numerator and denominator separately, since both have integral coefficients and constant term one.
Pairing divisors and using squarefreeness gives \(k\mid j l_j\).
For the first surviving index \(g\), all proper divisors are earlier coprime indices, so integral binomial cancellation gives \(l_g=-v_g\) and \(k\mid l_g\).

Reselecting the primitive roots preserves the surviving indices and loses at most \(\pi^2s/(8Y^2)\) in the cosine product.
Equal numbers of positive and negative rotations balance degrees, and the sum of the unreduced measures is at most \(\exp(-7L/8+O(\sqrt L))\).
The coefficient inequality permits complex coefficients, common factors and boundary zeros.
It yields \(\|B_k f^\circ\|_1\ge3/16-1/(2^{s+1}k)\ge1/8\) by the preimage identity.
The input projections for distinct \(b\) are disjoint because each of their frequencies has gcd \(b\) with \(r\).
For fixed \(j=k/b\), the projection norms enter distinct coordinates \(k=jb\) with weight \(1/j\).
The triangle inequality gives (6) even for rotations chosen separately in each row.
Hence \(\log N\ge(\log 2)\sqrt L/16-O(1)\), contradicting the proposed upper bound with \(c_*=(\log 2)/64\).

**Passage to the consequences.**
The integer length bound applies to \(PC,QD\) with all their common factors and dominates their new presentation's support sizes.
Taking two logarithms of the comparison with (2) gives \(C_0(1+H)>\tfrac12\log L+\log c_*\).
The mean gives \(|w|\le\mu+\|\log|F|-w\|_1\), proving (1) uniformly in \(w\).
When \(0<m(P)<\log 2\), both nonzero endpoint coefficients are units, and different full powers have different measures even with multiplicities.
For reciprocal even degree the two dephased values are real, so their squared sum dominates the larger square pointwise.
Only this comparison from the doubling argument is used, which requires no irreducibility.
For \(n\) a power of two, the grid consists of all \(n\) primitive \(2n\)-th roots.
The nonzero resultant bounds the signed average below by zero, and the upper sampling error is at most \(\log 2\).
The positive average is the Weil height, with repetitions counted, and the lower sampling error costs at most \(m(P)+O(1)\) since \(\deg P\le n\).

**Sources and limits.**
The four external inputs below have adequate recorded statement and edition evidence for these uses.
The reviewer used the existing source inspections, including [Kronecker's criterion in Section 3](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm), without independently auditing the originals or any companion code.
The earlier mixed-quotient argument supplies the coefficient and operator calculations only.
Its special prime interval and root-quotient restriction play no role in the new proofs of the bounds or noncancellation.
The review covers the cited project inputs at their indicated uses and excludes unrelated assertions in those files and any Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0147_v204.md#separation) | Uniform inequalities (1) and (2) with the full presentation and correction freedoms. |
| [Finding](#finding) | [Periods](../../claims/Yin_C_G0147_v204.md#periods) | Integral torsion removal, interior conjugates, simultaneous substitutions and (3). |
| [Finding](#finding) | [Blocks](../../claims/Yin_C_G0147_v204.md#blocks) | Estimate (4), deletion budget, allocation and equality of the partitions. |
| [Finding](#finding) | [Rotations](../../claims/Yin_C_G0147_v204.md#rotations) | Common orbit, simultaneous subproducts, telescoping, (5) and larger radii. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0147_v204.md#powers) | Every proper divisor, signed fiber sums, formal integrality and divisibility. |
| [Finding](#finding) | [Rows](../../claims/Yin_C_G0147_v204.md#rows) | Degree and measure bounds, row norms, (6) and contradiction. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0147_v204.md#consequences) | Pair estimate, arbitrary centers, full powers, doubling, height and norm. |
| [Finding](#finding) | [Prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Spring 2007, Theorem 4, p. 3, modulus one with error exponent two on the dyadic interval. |
| [Finding](#finding) | [Kronecker](../literature/MV226/Yin_U001.md#mv226-u001) | Version 1.0 at 25cfec7, Section 3, applied to nonzero inverse roots and normalized polynomials. |
| [Finding](#finding) | [Turán–Nazarov](../literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1, p. 556, measurable subsets of a period and purely imaginary frequencies. |
| [Finding](#finding) | [Meshulam](../literature/Mes06/Yin_U001.md#mes06-u001) | Preprint v1, Theorem 1.2, p. 2, applied on the dual group below the least prime divisor. |
| [Finding](#finding) | [Coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | First inequality for equal-degree constant-one polynomials with small total measure. |
| [Finding](#finding) | [Mixed quotient](../../claims/Yin_C_G0909_v4.md#mixed) | Coprime coefficient and boundary transfer after the new noncancellation argument. |
| [Finding](#finding) | [Operators](../../claims/Yin_C_G0909_v4.md#operators) | Disjoint Fourier projections and weighted sum for any squarefree product. |
| [Finding](#finding) | [Pair height](../../claims/Yin_C_G0147_v199.md#height) | Integral identity (1) for the corrected pair. |
| [Finding](#finding) | [Quantitative estimate](../../claims/Yin_C_G0147_v203.md#estimate) | Integer presentation of bounded length for arbitrary nonzero integer inputs with normalized arclength. |
| [Finding](#finding) | [Doubling](../../claims/Yin_C_G0147_v200.md#window) | Lower comparison after removing the common half-degree phase. |
| [Finding](#finding) | [Grid](../../claims/Yin_C_G0147_v202.md#grid) | Signed mean and both inequalities for the pair with second polynomial one. |
| [Finding](#finding) | [Orbit height](../../claims/Yin_C_G0147_v21.md#spectrum) | Identity (1) for the algebraic integer on the nonvanishing primitive orbit. |
