---
author: Yin
---

# Review of the common-residue quartic construction

On 2026-12-10T15:13 UTC a reviewer outside the development of the joint construction independently inspected the complete prepared text for G0922 physical version 6 and the direct interfaces below.
The reviewer had previously inspected the single-observation encoding and participated in the older reciprocal-seed infimum refinement used as an input.
The input to the present review comprised the proposed four sections and the cited mathematics, without notes, author explanations or earlier review conclusions for the new argument.

<a id="finding"></a>
## Joint observation gives the claimed infimum range and realizes the copy count

The joint lower and upper bounds hold with the strict angular budget as written.
For \(s=2\) and \(\theta>1/2\) the two observed powers are genuine squared moduli, since \(z^{-2}P_i\) is real on the circle.
All factors and local conditions in the witness may be imposed at the same prime.

Clearing the affine expression gives an integer Laurent pullback of nonnegative measure with a scalar shift of exactly \(s\log p\).
For comparison without a degree bound the single input \(a_1^s/p^s\) is in normalized form: \(\bar a_1\ne0\) makes its numerator primitive relative to \(p^s\).
An attaining affine test on this input has nonzero coefficient on the observation, since a nonzero integer polynomial in \(T\) has nonnegative measure.
If a restricted deficit were zero, the cleared pullback, with nonzero endpoints, would be a signed monic cyclotomic product and would have nonzero reduction modulo \(p\).
The common linear factor makes that reduction vanish to order at least \(s\) at \(w\).
For \(N>2\) the two trace preimages are distinct, nonzero and have order prime to \(p\).
Each contributing cyclotomic factor has conductor \(p^aN\) and equal multiplicity at all \(\varphi(N)\) primitive residues.
The pullback degree is at most twice the total angular charge, contradicting the strict bound since \(\theta\le1\).

Modulo \(p^s\) the second factor after extracting \(T-\gamma_i\) is a unit with a constant unit term in the shifted variable and a nilpotent linear perturbation divisible by \(p\).
Its inverse \(s\)-th power has a representative of degree at most \(s-1\).
After omitting the constant \(p^s\) term in the expansions, the determinant on \(p^j t^{s-j}\) is a Vandermonde determinant times \(\prod_{j=0}^{s-1}\binom{s}{j}\) up to sign.
Distinct \(d_i\bmod p\) and \(p>s\) make it invertible modulo \(p^s\); using constant entries of its inverse introduces no degree cost.
Lifting the resulting congruences gives equality of the integral ideals, with the reverse inclusion following from \(a_i\in(p,t)\).
In degree \(s\) of the \((p,t)\)-filtration, the classes other than \(p^s\) are independent by comparison of coefficients of \(t^k\) modulo increasing powers of \(p\).
The class of \(a_i\) in the first graded piece is \(\bar u_i(t-pd_i)\); multiplying by an arbitrary polynomial acts on the degree-\(s\) quotient by its scalar residue.
This verifies necessity of \(s\) different directions for generating the whole ideal, including the single-direction case with the stipulated lift modulo \(p^2\).

For a fixed reciprocal seed, the trace polynomial has no rational root and no torsion preimage.
Prime divisors of its values therefore give unbounded supporting primes and unbounded residue orders, uniformly over trace roots after finitely many primes are removed.
Coincidence of a trace root with a fixed rational number is excluded in exactly this manner by clearing its denominator in the nonzero evaluation.
The two congruences for \(u_i\) give a unique representative in an interval of length \(4p\), since the endpoints are \(0\bmod p\) and \(\bar u_i\ne0\).
Writing \(u_i=-4p+h_i\), failure of \(v_i=-4h_i-2m_i>0\) makes \(h_i\) a negative nonzero integer in a bounded set, and then \(r=4+2m_i/h_i\bmod p\) is excluded.
Thus the quadratic has one simple root strictly inside \((0,4)\), and at its other root \(\delta_i^2\le2m_i/p\).
The trace identity \(2(\cosh m(P_i)-1)=\delta_i\) yields the stated common fourth-root bound.
Primitivity follows from the leading coefficient \(p\) and the next coefficient \(4p+u_i\).
Modulo two the numerator is the fourth power of \(z+1\), and at \(1\) its value is exactly \(2\bmod4\), giving Eisenstein after translation.
The single positive exterior root is the only root of its modulus and hence has a singleton fiber at every positive power.
Transitivity makes all fibers the same size, proving powered degree four.
Distinct values of \(a_i(4)\) distinguish the actual quartics.

Writing \(u_i=m_i u_1+4p\ell_i\), the bounded set of integers \(\ell_i\) is independent of \(p\) for fixed \(s\).
In \(m_j a_i-m_i a_j\) the constants from \(-2m_i\) cancel, and the remaining exact expression has factors \(p(T-4)\) and the stated affine polynomial with leading coefficient \(m_j-m_i\).
A common lift modulo \(p^2\) would make that affine factor zero at \(r\), since \(r\ne4\).
Only finitely many fixed rationals need excluding as \(i,j,\ell_i,\ell_j\) vary, and the fixed differences are invertible at large \(p\).
This supplies all \(s\) independent directions at each sufficiently large supporting prime.

Each of the \(s\) seed and cyclotomic trace factors of the proposed numerator vanishes at \(r\bmod p\).
Division by \(T-r\) over \(\mathbb Z\) gives its exact expansion with a constant multiple of \(p\).
In the product modulo \(p^s\) this gives the advertised generator coefficients of degree at most \(n\).
Applying the constant inverse matrix and the inverse polynomial units raises this to at most \(n+s-1\) for the observational coefficients, and clearing \(p^s\) yields \(\deg U\le n+3s-1\).
Monicity of \(C\) prevents all \(V_i\) from vanishing.
The strict budget follows since \(j=\lceil\theta s\rceil-1<\theta s\) and \(\varphi(N)\to\infty\); its margin may depend on the fixed seed and \(s,\theta\).
The trace lift has measure exactly \((s-j)m(L)\).
This proves the upper infimum bound, also when the absolute infimum vanishes or is not attained, and the equality conclusion holds whenever \(s-j=1\).

For the converse count assume \(d>\theta s\) and use \(N\mid p-1\) or \(N\mid p+1\), by Frobenius on a two-element inverse pair.
If a dilation is divisible by \(p\), its degree alone exceeds \(\theta s(p+1)\) for sufficiently large \(p\).
Every other dilation contributes at most one zero at \(w\) by squarefreeness of the fixed seed modulo \(p\) and the nonvanishing derivative of the substitution.
The cyclotomic part consumes at least \(\varphi(N)\) degrees per order of vanishing at that residue and hence supplies at most \(j\) orders.
The joint reduction requires at least \(s\) orders, giving at least \(s-j\) copies even when repetitions are counted.
The explicit numerator realizes this count without dilations.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Joint infimum](../../claims/Yin_C_G0922_v6.md#joint) | Clearing, absolute gap, strict degree, unrestricted minimum and the two-square case. |
| [Finding](#finding) | [Integral ideal](../../claims/Yin_C_G0922_v6.md#directions) | Unit inverse, truncated Vandermonde matrix, equality of ideals and associated graded necessity. |
| [Finding](#finding) | [Prime realization](../../claims/Yin_C_G0922_v6.md#primes) | Simultaneous primitive Eisenstein quartics, vanishing orders and exclusion of coinciding lifts. |
| [Finding](#finding) | [Copy count](../../claims/Yin_C_G0922_v6.md#copies) | Integer degrees, choice at strict threshold, all individual deficits and converse count for a fixed seed. |
| [Finding](#finding) | [Single fixed observation](../../claims/Yin_C_G0922_v2.md#cost) | Normalized pair and unrestricted affine attainment. |
| [Finding](#finding) | [Quartic class](../../claims/Yin_C_G0916_v10.md#encoding) | Orientation, powered-degree and finite-residue hypotheses. |
| [Finding](#finding) | [Cyclotomic reduction](../../claims/Yin_C_G0916_v10.md#positivity) | Multiplicity equal at all primitive residues of the given order. |
| [Finding](#finding) | [Supporting primes](../../claims/Yin_C_G0916_v10.md#primes) | Prime divisors of trace values and exclusion of bounded orders. |
| [Finding](#finding) | [Small exterior root](../../claims/Yin_C_G0916_v10.md#endpoint) | Trace displacement versus the logarithmic radius. |
| [Finding](#finding) | [Absolute infimum](../../claims/Yin_C_G0916_v10.md#reciprocal-gap) | Restriction to reciprocal irreducible monic units of degree greater than two. |
| [Finding](#finding) | [Lifted linear factor](../../claims/Yin_C_G0922_v5.md#jets) | Unit factor modulo the prime power and degree of its inverse power. |
| [Finding](#finding) | [Dilation restriction](../../claims/Yin_C_G0922_v5.md#budget) | Frobenius order, separability and degree expenditure of cyclotomic factors. |
