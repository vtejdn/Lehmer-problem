---
author: Yin
---

# Independent review of rational powers, cyclotomic obstructions and record corrections

<a id="finding"></a>
## Whole-proof finding

At 2026-12-28T11:43 UTC I completed an independent mathematical review for Sheng Yin of all five sections of [C962 v3](../../claims/Yin_C_G0962_v3.md#cost), through (8) and the concluding bounds.
The supplied text before assessment had SHA-256 `C102BB612DD44830F9BC42A5EC1BA7CD40EE6B9D50648C50C335DAA51023F561`.
I was the separate reviewing agent and had no role in developing or repairing the proof.
I formed and reported my initial findings from the fixed text and necessary mathematical passages before consulting prior findings or assessments.
I then checked the selected inputs, their applicability and the recorded source evidence.
The arguments prove the stated results under their respective hypotheses.
I found no unresolved source issue affecting these applications.

### Height and removal of the denominator

The boundary logarithms are integrable even at common zeros, and their maximum is the second logarithm plus the positive part of the difference almost everywhere.
This gives exactly \(H=\mu+J_k\) for probability arclength.
A common shift gives two nonzero integer polynomials with unchanged height and quotient, as required by the short presentation bound.
Its length estimate allows common factors, \(H=0\) and unbounded degree.
I checked the construction through the entropy collision, including the first surviving integer coefficient after division by the analytic denominator and the bound \(\sum_x v_x\le2|S|\) on the full output list.
The constant \(C\) in (1) is absolute.

For any prime element \(\pi\) in the Laurent ring, (1) gives
\[
 v_\pi(U)+(k-1)v_\pi(V)=(k-1)v_\pi(P)+k v_\pi(D).
\]
The left side is nonnegative, so \(v_\pi(P)\le1\) excludes a negative \(v_\pi(D)\), including at integer primes.
Localization makes \(z\) a unit.
Submultiplicativity gives the claimed length bound, and \(A'=PD\) gives the reverse estimate everywhere by \(|A'|^k=|P|\,|P^{k-1}D^k|\).
Thus the uniform equivalence is for bounded \(\mu\) and fixed \(k\).
At \(k=2\), the logarithm of the new length is at most \(2\exp(C(1+\mu+J_2))\), giving the stated weaker rate.

### Orders and reduction

Separate monomial shifts preserve all tested orders because \(a\xi\ne0\).
In every characteristic the least exponent of \(s\) in \(U(a\xi(1+s))\) is the multiplicity at \(a\xi\), and likewise for \(V\).
Each product coefficient has support in the translated sumset.
For \(n\mid N\) with \(n>1\), separability and the divisor factorization identify the full set of roots of \(\Phi_n\).
If the sumset has fewer than \(q\) elements, each remainder modulo \(x^n-1\) has fewer than \(q\) terms.
I checked the tensor argument for the minimum support bound, where a missing coefficient forces independence in each prime coordinate and the Chinese remainder theorem separates any two columns.
Thus vanishing on \(\Omega_n\) annihilates the remainder, including by direct evaluation for \(n=1\).

Lower total orders would give a nonzero product coefficient of total degree below \(e\) on an \(N\)-th root, contradicting (4).
A coefficient from a minimizing pair can therefore survive on \(\Omega_{N/p}\) only at the identical pair.
Disjointness excludes this, and reduction modulo each \(x^{N/p}-1\) sums the array over precisely the \(p\)-coordinate.
The array survives modulo \(x^N-1\) by evaluation at the minimizing primitive root.
Every nonzero array with those zero line sums has at least two nonzero last-coordinate slices, each inheriting the other line sums.
Induction gives at least \(2^r\) nonzero entries, including for \(r=1\), proving (3).

Multiplicativity of content gives the primitive identity up to sign before reduction, so no whole factor disappears even if the original content vanishes.
The order difference for \(U_*,V_*\) is \(-\operatorname{ord}P_*\) modulo \(k\), also when the characteristic divides \(k\).
Only \(N\) must be prime to the characteristic.
Equal order pairs would violate (5), and reducing primitive parts cannot enlarge supports.
The sumset bound by \(\ell(U)\ell(V)\) yields (6) uniformly in \(k\) without squarefreeness.
For (7) the square contributes even order and the second polynomial is one.

### Examples and integral forms

The simple primitive roots contribute order one and every point of \(\Omega_{N/p}\) contributes order zero, since \(P_0\) has no root of unity.
For \(q>2^r\), (6) gives \(C(1+\mu+J_k)\ge\log(r\log 2/2)\).
The two-term multiple shows why a general multiplier escapes (7).
The irreducible examples have zero measure.
For hypothetical positive shrinking inputs, the irreducible reciprocal factor is separable and coprime to \(\Phi_N\), so the product is squarefree and reciprocal with unchanged measure.
Choosing \(r\) after each input permits any prescribed finite lower target.

In the Gram projection all earlier coefficient vectors lie in the kernel of \(M\).
The initial projected coefficient \(c\) is a positive integer, and the root formula and semidefinite Cauchy inequality give \(2\log c\le2m(A)\le\log c+m(G_0)\).
This argument needs no nontorsion root of odd multiplicity.
Writing \(T=2m(B)+\Gamma\) gives \(m(G_0)\le\mu+T\) and \(J_2\le T+\log c\le\mu+2T\), which transfers the lower bound for \(\mu\le1\).

### Strict records

Finite attainment at bounded degree and strict decrease give monic irreducible units along a shrinking sequence, reciprocal below Smyth's strict threshold.
A degree loss under powering would give a lower-degree norm with positive total measure at most \(\mu\), since all extensions of a fixed embedding of the power field have the same modulus on \(\alpha\).
Hence distinct roots have nontorsion quotient.
At most one tested point can be a root in characteristic zero, so both sets in (5) contain zero for the stated \(N\) with \(r\ge2\).
The proposed odd-order criterion after reduction suffices for \(k=2\), with no assertion that suitable reductions exist.

Removing a common factor subtracts its nonnegative measure multiplied by \(k\), and removing separate contents or monomials cannot increase the height.
Conjugating a witnessing equation back to \(\alpha\) preserves the minimal polynomial and twist order.
The identity \(\beta_i^{b_i t_i}=\alpha^{u_i t_i}\) gives field inclusion even for negative \(u_i\).
Divisibility of the record unit class by an integer greater than one would give smaller positive measure in degree at most the record degree.
The norm equation modulo torsion and coprimality therefore give \(b_i\mid[\mathbb Q(\beta_i):\mathbb Q(\alpha)]\).
The unit height scales by \(|u_i|/b_i\), and adjoining the twist and a radical bounds the relative degree by \(b_i\varphi(t_i)\).
Counting multiplicities on both sides gives the total \(\delta=\mu(1+kW)\).

Both normalized polynomials have constant term one after separate signs, and the order at \(\alpha\) is \(-1\) modulo \(k\) in the quotient even after cancellation.
Thus the first absolute moment theorem applies with center zero when \(\delta\) is sufficiently small, uniformly in degrees, powers and cyclotomic factors.
The identity \(2\max(x,y)-x-y=|x-y|\) gives the integral \(2H_0-\delta\le2H\).
Bounded \(J_k\) forces \(\delta\) away from zero, while \(\delta\le2H\) gives the matching upper bound on \(kW\).
For any fixed \(\epsilon>0\), a subsequence with \(\delta\le\mu^\epsilon\) would force \(H\gg(\epsilon\log(1/\mu))^{1/8}\), since \(L^{1/8}/(\log L)^3\to\infty\).
This contradicts the second cost regime and proves (8) after subtracting one from \(\delta/\mu\).

### Evidence and limits

I checked the retained source inspections at the cited passages, including the distinction between total logarithmic measure and normalized height.
I used [R1527](Yin_R_G1527_v1.md#finding) for the underlying first moment proof after checking its bindings and matching the 27,339-byte proof body to the reviewed SHA-256 `81D2BE5C3966C0AB361F09B0D31AD36F56AC64CA21CCF00E5124A5A1C67AD31A`.
I checked the theorem's application here and did not repeat its full analytic proof, re-audit the original publications or review unrelated results in the cited Claims.
The record obstruction concerns the specified class of factors.
This review establishes neither the existence of shrinking records nor a bounded-cost construction on them and gives no Task completion verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Cost](../../claims/Yin_C_G0962_v3.md#cost) | Height identity, (1)–(2), squarefree valuation argument, both directions and the rate loss. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0962_v3.md#orders) | Full (3)–(4), all allowed fields, Hasse coefficients, minimizing pair and array induction. |
| [Finding](#finding) | [Test](../../claims/Yin_C_G0962_v3.md#test) | Full (5)–(7), primitive parts, reduction, exponent uniformity and square multiples. |
| [Finding](#finding) | [Cyclotomic examples](../../claims/Yin_C_G0962_v3.md#cyclotomic) | Both classes, quantifier order, unrestricted multiple and integral Gram estimate. |
| [Finding](#finding) | [Record corrections](../../claims/Yin_C_G0962_v3.md#records) | Characteristic distinction, normalization, twists, multiplicities, both regimes in (8) and the reverse estimate. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Probability arclength, integrability, monomial shifts and the root formula. |
| [Finding](#finding) | [Denominator estimate](../../claims/Yin_C_G0147_v289.md#denominators) | Pair height identity and denominator cost only. |
| [Finding](#finding) | [Short presentation](../../claims/Yin_C_G0147_v203.md#estimate) | Exact integral quotient and absolute length bound for arbitrary nonzero pairs. |
| [Finding](#finding) | [Translations](../../claims/Yin_C_G0147_v203.md#shifts) | Box growth and disjoint mass increments for the length estimate. |
| [Finding](#finding) | [Collision](../../claims/Yin_C_G0147_v203.md#rounding) | Rounded entropy, common kernel and length. |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | Energy and separation for nonzero integer combinations. |
| [Finding](#finding) | [Digits](../../claims/Yin_C_G0147_v199.md#entropy) | Gaussian comparison and moment bounds used in the collision. |
| [Finding](#finding) | [Gauss's lemma](../literature/Hun74/readme.md#primitive-products) | Multiplicativity of content over the integers and passage to Laurent polynomials. |
| [Finding](#finding) | [Cyclotomic inputs](../literature/Bel17/Yin_U001.md#bel17-u001) | Integral factorization, degree and irreducibility over the rationals. |
| [Finding](#finding) | [Minimum support](../../claims/Yin_C_G0144_v1.md#squarefree-cyclotomic-code) | Tensor proof of the lower bound for nonzero remainders at squarefree divisors greater than one. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0147_v289.md#gram) | First coefficient and projected scalar bound for all nonzero integral forms. |
| [Finding](#finding) | [Degree records](../../claims/Yin_C_G0933_v35.md#records) | Attainment, strict decreases, unit and reciprocal properties and all positive powers. |
| [Finding](#finding) | [Smyth's theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold in the shrinking sequence. |
| [Finding](#finding) | [Norm hypotheses](../../claims/Yin_C_G0345_v336.md#statement) | Unit, primitivity, distinct powers and coprime exponents. |
| [Finding](#finding) | [Norm calculation](../../claims/Yin_C_G0345_v336.md#norm) | Field inclusion, integrality, relative degree divisibility and total measure ratio. |
| [Finding](#finding) | [First moment](../../claims/Yin_C_G0147_v211.md#statement) | Surviving divisor, small positive total measure, uniformity and center zero. |
| [Finding](#finding) | [Centering](../../claims/Yin_C_G0147_v211.md#conclusion) | Absolute constant at sufficiently small total measure. |
| [Finding](#finding) | [Prior independent proof review](Yin_R_G1527_v1.md#finding) | Matched v211 proof body, selected statement and scope of the underlying proof evidence. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Comparison to the unrestricted positive gap only. |
