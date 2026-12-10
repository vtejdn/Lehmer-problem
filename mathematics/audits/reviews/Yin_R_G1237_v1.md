---
author: Yin
---

# Review of simultaneous power resultants with one possible denominator prime

At 2026-12-10T17:18 UTC the reviewer independently examined all four sections of registered G0910 physical version 5 and the fixed interfaces used in its conclusions.
The reviewer had reviewed earlier G0910 trace-prefix estimates and developed a separate approximation result for a different Salem family.
The reviewer did not develop the random polygon blocks or the arithmetic perturbation in this version and received no development discussion for it.

<a id="finding"></a>
## Simultaneous concentration, preservation of the prefix and irreducibility over the rationals

All the estimates in (1) can hold for the same irreducible polynomial, for each sufficiently large degree in the specified unbounded sequence and any subsequently prescribed modulus prime to \(q\).
The positive limiting logarithmic measure is that of the chosen Salem number, and the irreducible outputs require a denominator at \(q\).
The comparison of the discriminants and the squared resultant in \(\operatorname{disc}(P P_{[p]})\), together with the normalized Vandermonde row norms, gives
\[
   d^{-1}\log|\operatorname{Res}(P,P_{[p]})|
        \le \log(2d)+(2-1/d)(p+1)m(P)
\]
when both individual absolute discriminants exceed one.
Thus the logarithmic order claimed in the fixed bounded-measure construction is attained.

The density has Fourier coefficients \(\epsilon/2\) at \(1,-1\) and \(-\epsilon/2\) at each signed prime in \(S\).
In the cross expectation only \(k=1\) survives, since \(pk\) for a prime \(k\) cannot belong to the positive frequency support.
The coefficient \(-1/(2|k|)\) of the logarithmic kernel, summed over both signs, gives \(+\epsilon^2/4\).
All four sign choices for two different sampled indices have the same expectation by evenness and independence.
The kernels for different indices have bounded second moments since multiplication by a nonzero integer preserves a uniform upper density bound and \(\log^2|1-e(t)|\) is integrable.
Disjoint pairs of indices have zero covariance, and the \(O(m^3)\) overlapping ordered-pair terms have bounded covariance by Cauchy–Schwarz.
Their sum divided by \(m^2\) therefore has variance \(O(1/m)\).
For a discriminant the squared Vandermonde gives the ordered sum over distinct roots, whose independent-index mean is bounded below per term.
The remaining same-index terms use the nonzero frequencies \(p\pm1\) or \(2b\), with total absolute expectation \(O_S(m)\).
Markov's and Chebyshev's inequalities and a finite union bound give (3) with one positive \(c_0\) and finite \(C_0\) over the entire fixed set of powers.

The lengths \(L,n\) are coprime to each other and to every chosen power \(b\).
Thus the \(b\)-th powers of all roots of \(z^k-u\) are the full set of roots of \(z^k-u^b\) for either polygon length \(k\).
Within \(V\) the mixed log resultant is multiplied by \(L\), and the discriminant gains the \(2m\) diagonal polygon terms \(L\log L\) alongside \(L\log|\operatorname{disc}H_{[b]}|\).
In \(U\) the phase interval gives a uniform lower bound at every self-comparison in use, so the mixed log resultant is at least \(-O_S(n)\) and the discriminant logarithm is \(2n\log n+O_S(n)\).
Such a phase interval exists because the forbidden phases form a finite set.

Between \(U,V\), evaluating one binomial on the other gives the single absolute difference of the powered parameters for each binomial pair by \(\gcd(n,L)=1\).
Conditional on the angle of \(U\), every contributing integer multiple of \(t_i\) still has a bounded density, uniformly in \(n,L\).
This bounds the expected sum of the negative parts by \(O_S(m)\).
The same estimate applies to \(Q,V\) with their fixed circle conjugates, and \(Q,U\) contributes only \(O_{Q,S}(1)\) by the bounded density on the phase interval.
The real off-circle conjugates of the fixed block approach zero or infinity under the large binomial exponents, giving bounded negative parts.
The fixed discriminants are nonzero by preservation of degree under powers of a Salem number, and its mixed resultants are nonzero by positive height.
The probability that all cross-block negative parts together exceed \(Lm\) is \(O_{Q,S}(1/L)\), so a single sample satisfies their bound and all high-probability estimates in (3).
The possible root collisions relevant to these finite comparisons are null events.
No preservation of every power degree is required of the intermediate polygon product.

With \(m=\lfloor\eta\log L\rfloor\) and \(C_0\eta<1\), the positive \(2Lm\log L\) in the block discriminant dominates \(C_0 Lm^2\) and the losses of order \(Lm\).
The mixed gain \(c_0 Lm^2\) also dominates all losses of order \(n+Lm=O_S(Lm)\).
This gives strict positive margins in both estimates prior to approximation.
Since \(d=d_0+2n+2Lm\), the normalized mixed logarithms are \(\gg_S\log d\) and the zero coefficient block through \(L-1\) has length \(\gg_S d/\log d\).
For the optional slower choices \(m\to\infty,\ m\le\eta\log L\), the same comparisons give the stated tradeoff \(L-1\asymp_S d/m\) and normalized lower bound \(\gg_S m\).
Both real blocks are monic reciprocal with unit constant term and no coefficients between the constant and degree \(L\).
Thus logarithmic differentiation of the completed reciprocal polynomial gives the power sums of \(Q\) on this entire prefix.

The simple real roots of the trace polynomial lie strictly within their indicated intervals, so root signature persists in an open neighborhood of its real coefficients.
The finitely many powered discriminants and resultants vary continuously there, as does the log of the exterior root.
The first \(L-1\) leading trace coefficients are integral and can be fixed exactly because the passage to monic reciprocal lifts is triangular with diagonal one.
The integral reference lift has the same coefficient block at both reciprocal ends, since \(d-d_0>L-1\), and is itself the lift of a monic integer trace polynomial.
Coefficientwise congruence to that trace polynomial gives the desired congruence of the full lifts.

Fixing \(M\) after the choice of \(d\) permits arbitrarily fine meshes \(M/q^h\) for the free nonconstant coefficients.
After those coefficients are fixed, choose arbitrarily large \(J\) coprime to \(g=d/2\).
For the constant numerator the prescribed class modulo \(M\) and the class one modulo \(q\) give mesh \(Mq/q^J\) by the Chinese remainder theorem, keeping its valuation exactly \(-J\).
Every intermediate coefficient can then be placed strictly above the line from \((0,-J)\) to \((g,0)\), including the initially fixed integral ones.
At any root of \(q\)-adic valuation greater than \(-J/g\) the constant term alone has smallest valuation, and below \(-J/g\) the leading term alone does.
Thus all such roots have valuation \(-J/g\), so the constant valuation of a rational monic factor forces its degree to be divisible by \(g\).
The irreducible trace polynomial is totally real and has a root strictly between \(-2\) and \(2\), where the discriminant \(x^2-4\) of its inverse quadratic lift is negative.
It cannot be a square in the trace field, giving the full irreducible degree \(2g\).
An integral lifted root would have a monic integral minimal polynomial and hence, by the same triangular transformation, an integral trace polynomial, contradicting the prescribed constant valuation.
The coefficients lie in \(\mathbb Z[1/q]\) and every positive power retains degree by uniqueness of the largest-modulus conjugate.
The open perturbation thus preserves the complex bounds with all exact traces, while the only possible denominator prime is genuinely needed.

The geometric count and quotient-error inequalities invoked at the end apply to the real monic reciprocal powered lists, each with constant one, equal degree, bounded total logarithmic measure and no common roots.
The lower bound in (1) forces divergent root-mean-square signed arc counts and divergent error for every degree-\(O(d)\) sequence of real approximants at every \(p\in S\).
The construction permits each modulus separately and approaching the chosen Salem measure to within \(1/d\), with no bound on the exponent of the denominator.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Simultaneous conclusions](../../claims/Yin_C_G0910_v5.md#statement) | Quantifiers in (1), degree and measure, divisibility away from the denominator and the upper scale from Hadamard. |
| [Finding](#finding) | [Angular expectations](../../claims/Yin_C_G0910_v5.md#energy) | Fourier sign and normalization, bounded moments, overlapping covariances, diagonal terms and finite simultaneous choice. |
| [Finding](#finding) | [Reciprocal blocks](../../claims/Yin_C_G0910_v5.md#blocks) | Polygon identities, phase choice, bounds on all cross terms, positive discriminant margins, trace prefix and optional tradeoff. |
| [Finding](#finding) | [Arithmetic perturbation](../../claims/Yin_C_G0910_v5.md#arithmetic) | Openness, fixed integral coefficients, independent modulus, denominator valuation, both irreducibility steps and geometric consequences. |
| [Finding](#finding) | [Degree-ten seed](../../claims/Yin_C_G0345_v131.md#minus) | The allowed example is a Salem minimal polynomial with one positive exterior root. |
| [Finding](#finding) | [Full-resultant criterion](../../claims/Yin_C_G0911_v1.md#window) | Distinction between the integral degree-preserving units in the criterion and the localized rational outputs. |
| [Finding](#finding) | [Fourier kernel](../../claims/Yin_C_G0917_v2.md#angular) | Fourier coefficient of the circle logarithm for probability angular measure. |
| [Finding](#finding) | [Bound from signed counts](../../claims/Yin_C_G0911_v16.md#counts) | The centered \(L^2\) count and its root-mean-square signed arc equivalent on these reciprocal lists. |
| [Finding](#finding) | [Real trace-quotient correction](../../claims/Yin_C_G0911_v15.md#correction) | Consequence for the full-circle error uniformly over approximants of bounded degree ratio. |
